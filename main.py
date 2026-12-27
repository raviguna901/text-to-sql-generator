
import os
import modal

from pydantic import BaseModel, Field
from typing import List

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import (
    StrOutputParser,
    PydanticOutputParser
)
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough,
    RunnableBranch
)


# --------------------------------------------------
# 1. MODAL CONFIGURATION
# --------------------------------------------------

app = modal.App("text-to-sql-generator")

image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install(
        "langchain",
        "langchain-google-genai",
        "pydantic",
        "fastapi"
    )
)


# --------------------------------------------------
# 2. STRUCTURED OUTPUT
# --------------------------------------------------

class SQLResponse(BaseModel):
    sql_query: str = Field(
        description="Generated SQL query, or empty string if unclear"
    )

    explanation: str = Field(
        description="Explanation of the SQL query or missing information"
    )

    tables_used: List[str] = Field(
        description="Tables explicitly available in the schema and relevant to the request"
    )

    conditions_applied: List[str] = Field(
        description="Conditions applied or unresolved conditions"
    )


# --------------------------------------------------
# 3. BUILD TEXT-TO-SQL PIPELINE
# --------------------------------------------------

def build_pipeline():

    # Initialize Gemini
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY is missing")

    llm = init_chat_model(
        "gemini-3.5-flash-lite",
        model_provider="google_genai",
        api_key=api_key,
        temperature=0
    )

    str_parser = StrOutputParser()

    parser = PydanticOutputParser(
        pydantic_object=SQLResponse
    )

    # --------------------------------------------------
    # 4. ANALYSIS CHAINS
    # --------------------------------------------------

    intent_prompt = ChatPromptTemplate.from_template("""
    Identify the user's database query intent.

    Possible intents:
    SELECT, COUNT, SUM, AVG, MAX, MIN,
    GROUP_BY, ORDER_BY, JOIN, OTHER.

    Return only the appropriate intent.

    QUESTION:
    {question}
    """)

    intent_chain = intent_prompt | llm | str_parser

    schema_prompt = ChatPromptTemplate.from_template("""
    Analyze the provided database schema.

    Identify available tables and columns.
    Do not invent any table or column.

    DATABASE SCHEMA:
    {schema}
    """)

    schema_chain = schema_prompt | llm | str_parser

    ambiguity_prompt = ChatPromptTemplate.from_template("""
    Check whether the user's question can be answered
    using only the supplied database schema.

    Identify:
    - Undefined terms
    - Missing columns
    - Missing information
    - Ambiguous conditions

    Never assume missing details.

    DATABASE SCHEMA:
    {schema}

    QUESTION:
    {question}

    If there is no ambiguity, return exactly:
    No ambiguity

    Otherwise explain what is unclear.
    """)

    ambiguity_chain = ambiguity_prompt | llm | str_parser

    condition_prompt = ChatPromptTemplate.from_template("""
    Identify filtering conditions explicitly requested
    by the user.

    Use only columns available in the schema.
    Do not invent conditions.

    DATABASE SCHEMA:
    {schema}

    QUESTION:
    {question}

    Return comma-separated conditions.
    If none, return:
    None
    """)

    condition_chain = condition_prompt | llm | str_parser

    # --------------------------------------------------
    # 5. PARALLEL ANALYSIS
    # --------------------------------------------------

    analysis_chain = RunnablePassthrough.assign(
        analysis=RunnableParallel(
            intent=intent_chain,
            schema_info=schema_chain,
            ambiguity=ambiguity_chain,
            conditions=condition_chain
        )
    )

    # --------------------------------------------------
    # 6. SQL GENERATION CHAIN
    # --------------------------------------------------

    sql_prompt = ChatPromptTemplate.from_template("""
    You are a Text-to-SQL generator.

    Generate SQL using ONLY the provided database schema.

    Rules:
    1. Never invent tables or columns.
    2. Use only explicitly requested conditions.
    3. Do not assume missing information.
    4. Generate valid SQL.
    5. Use only tables and columns in the schema.
    6. Include only the four required output fields.
    7. Return structured output following the instructions.

    DATABASE SCHEMA:
    {schema}

    USER QUESTION:
    {question}

    ANALYSIS:
    {analysis}

    {format_instructions}
    """)

    sql_generation_chain = (
        sql_prompt | llm | parser
    )

    # --------------------------------------------------
    # 7. CLARIFICATION CHAIN
    # --------------------------------------------------

    clarification_prompt = ChatPromptTemplate.from_template("""
    You are a Text-to-SQL assistant.

    The request cannot safely be converted into SQL.

    Rules:
    1. Set sql_query to an empty string.
    2. Explain exactly what information is missing.
    3. Never invent tables or columns.
    4. Include a table in tables_used only if it is
       explicitly present in the schema and relevant.
    5. Include unresolved details in conditions_applied.
    6. Return only the required structured output.

    DATABASE SCHEMA:
    {schema}

    USER QUESTION:
    {question}

    ANALYSIS:
    {analysis}

    {format_instructions}
    """)

    clarification_chain = (
        clarification_prompt | llm | parser
    )

    # --------------------------------------------------
    # 8. CONDITIONAL ROUTING
    # --------------------------------------------------

    def is_clear_request(data):
        ambiguity = data["analysis"]["ambiguity"]
        return ambiguity.strip().lower() == "no ambiguity"

    response_chain = RunnableBranch(
        (
            is_clear_request,
            sql_generation_chain
        ),
        clarification_chain
    )

    # --------------------------------------------------
    # 9. COMPLETE APPLICATION PIPELINE
    # --------------------------------------------------

    def generate_sql_response(data):

        analysis = analysis_chain.invoke(data)

        response_input = {
            **analysis,
            "format_instructions": parser.get_format_instructions()
        }

        result = response_chain.invoke(response_input)

        return result.model_dump()

    return generate_sql_response


# --------------------------------------------------
# 10. MODAL HTTP ENDPOINT
# --------------------------------------------------

@app.function(
    image=image,
    secrets=[
        modal.Secret.from_name("google-api-secret")
    ],
    timeout=300
)
@modal.fastapi_endpoint(
    method="POST",
    label="text-to-sql",
    docs=True
)
def generate_sql(data: dict):

    schema = data.get("schema")
    question = data.get("question")

    if not isinstance(schema, str) or not isinstance(question, str):
        return {
            "error": "Both schema and question must be strings."
        }

    if not question.strip():
        return {
            "error": "Question cannot be empty."
        }

    try:
        pipeline = build_pipeline()

        result = pipeline({
            "schema": schema,
            "question": question
        })

        return result

    except Exception as e:
        return {
            "error": str(e)
        }
