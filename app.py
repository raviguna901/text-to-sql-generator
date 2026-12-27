
import streamlit as st
import requests
from datetime import datetime

# =====================================================
# CONFIGURATION
# =====================================================

API_URL = "https://ravikira901--text-to-sql.us-east.modal.run"

st.set_page_config(
    page_title="QueryAI | Text to SQL",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# LIGHT PREMIUM THEME
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* Global */
html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background: #F7F8FC !important;
    color: #172033 !important;
}

/* Force readable default text */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp div {
    color: inherit;
}

/* Main content */
[data-testid="stMain"] {
    background: #F7F8FC !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E5E7EF;
}

[data-testid="stSidebar"] * {
    color: #253047 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #E5E7EF !important;
}

/* Hero */
.hero {
    background: linear-gradient(115deg, #FFFFFF 0%, #F0EDFF 55%, #EEF4FF 100%);
    border: 1px solid #E1DCFF;
    border-radius: 22px;
    padding: 35px;
    margin-bottom: 25px;
    box-shadow: 0 5px 20px rgba(50, 40, 100, 0.04);
}

.hero h1 {
    color: #171B36 !important;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #566078 !important;
    font-size: 15px;
    line-height: 1.7;
}

.tag {
    display: inline-block;
    background: #EAE5FF;
    color: #6043C7 !important;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 800;
    margin-bottom: 14px;
}

/* Section titles */
.section-title {
    font-size: 19px;
    font-weight: 750;
    color: #202944 !important;
    margin: 24px 0 12px;
}

/* Metrics */
.metric {
    background: #FFFFFF;
    border: 1px solid #E6E8F0;
    border-radius: 15px;
    padding: 19px;
    box-shadow: 0 3px 12px rgba(20, 30, 60, 0.035);
    min-height: 100px;
}

.metric-label {
    color: #64708A !important;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #25234F !important;
    font-size: 25px;
    font-weight: 800;
    margin-top: 8px;
}

/* All headings */
h1, h2, h3, h4, h5 {
    color: #19233C !important;
}

/* Text areas and inputs */
.stTextArea textarea,
.stTextInput input {
    background: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border: 1px solid #CBD2E1 !important;
    border-radius: 11px !important;
    caret-color: #6546D7 !important;
}

.stTextArea textarea::placeholder,
.stTextInput input::placeholder {
    color: #778198 !important;
    -webkit-text-fill-color: #778198 !important;
    opacity: 1 !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #7759E8 !important;
    box-shadow: 0 0 0 2px rgba(119, 89, 232, 0.12) !important;
}

/* Labels */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #26334C !important;
    font-weight: 600 !important;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-color: #CBD2E1 !important;
}

[data-baseweb="select"] * {
    color: #172033 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #7654E8, #526FE8) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 11px !important;
    min-height: 43px;
    font-weight: 700 !important;
    transition: all 0.2s ease;
}

.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #6041CE, #405CD1) !important;
    box-shadow: 0 5px 15px rgba(92, 74, 210, 0.2);
}

/* Download button */
.stDownloadButton > button {
    background: #FFFFFF !important;
    color: #5036B5 !important;
    border: 1px solid #BDB2EF !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.stDownloadButton > button p {
    color: #5036B5 !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #EEF0F7 !important;
    border-radius: 10px;
    gap: 5px;
}

.stTabs [data-baseweb="tab"] {
    color: #49536B !important;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #5439C0 !important;
}

.stTabs [data-baseweb="tab-highlight"] {
    background: #7654E8 !important;
}

/* Code output */
[data-testid="stCode"] {
    border: 1px solid #DCE1ED !important;
    border-radius: 12px !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #E1E5EF !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #26334C !important;
}

/* Success */
.success-label {
    color: #16834B !important;
    font-size: 13px;
    font-weight: 750;
}

/* Divider */
hr {
    border-color: #E3E6EF !important;
}

/* Alerts */
[data-testid="stAlert"] p {
    color: inherit !important;
}

/* Footer */
footer {
    visibility: hidden;
}

/* Responsive */
@media (max-width: 768px) {
    .hero {
        padding: 23px;
    }

    .hero h1 {
        font-size: 28px;
    }

    .block-container {
        padding-top: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None

if "schema_input" not in st.session_state:
    st.session_state.schema_input = ""

if "question_input" not in st.session_state:
    st.session_state.question_input = ""


def apply_example():
    st.session_state.question_input = st.session_state.example_prompt


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="font-size:29px;font-weight:800;color:#202044 !important;">
        🧠 Query<span style="color:#7654E8 !important;">AI</span>
    </div>
    <p style="color:#778198 !important;font-size:11px;
    font-weight:700;letter-spacing:1px;">
        INTELLIGENT SQL GENERATOR
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "✨ SQL Generator",
            "📚 Query History",
            "ℹ️ About"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("#### ⚙️ Backend")

    st.markdown("""
    <div style="background:#F0FBF5;border:1px solid #C8EBD5;
    padding:13px;border-radius:12px;">
        <span style="color:#16834B !important;font-weight:700;">
        ● Modal API configured
        </span>
        <p style="font-size:11px;color:#547260 !important;">
        Cloud backend endpoint
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📊 Session Statistics")

    st.metric(
        "Queries generated",
        len(st.session_state.history)
    )

    st.divider()

    st.caption("Powered by Streamlit + Modal + Gemini")


# =====================================================
# SQL GENERATOR
# =====================================================

if page == "✨ SQL Generator":

    st.markdown("""
    <div class="hero">
        <div class="tag">✦ AI-POWERED DATABASE ASSISTANT</div>
        <h1>Talk to your database.</h1>
        <p>
        Transform natural language into SQL queries.
        No need to remember complex SQL syntax.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric">
            <div class="metric-label">⚡ AI ENGINE</div>
            <div class="metric-value">Gemini</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric">
            <div class="metric-label">☁️ BACKEND</div>
            <div class="metric-value">Modal</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric">
            <div class="metric-label">📈 SESSION QUERIES</div>
            <div class="metric-value">{len(st.session_state.history)}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">01 / Database Configuration</div>',
        unsafe_allow_html=True
    )

    schema = st.text_area(
        "Database Schema",
        key="schema_input",
        height=150,
        placeholder="""Example:

Table users(
    id INT,
    name VARCHAR,
    age INT,
    city VARCHAR
)

Table orders(
    order_id INT,
    user_id INT,
    amount FLOAT
)""",
        label_visibility="collapsed"
    )

    st.markdown(
        '<div class="section-title">02 / Ask your question</div>',
        unsafe_allow_html=True
    )

    examples = [
        "Choose an example...",
        "Show all users older than 25",
        "Find users from Hyderabad",
        "Count the total number of users",
        "Find the average age of users",
        "Show users sorted by age in descending order"
    ]

    st.selectbox(
        "Example questions",
        examples,
        key="example_prompt",
        on_change=apply_example
    )

    question = st.text_input(
        "Your question",
        key="question_input",
        placeholder="e.g. Show all users older than 25",
        label_visibility="collapsed"
    )

    generate = st.button(
        "✦ Generate SQL Query",
        type="primary",
        use_container_width=True
    )

    # =================================================
    # API REQUEST
    # =================================================

    if generate:

        if not schema.strip() or not question.strip():

            st.warning(
                "Please enter both database schema and question."
            )

        else:

            with st.spinner("AI is analyzing your question..."):

                try:

                    response = requests.post(
                        API_URL,
                        json={
                            "schema": schema,
                            "question": question
                        },
                        timeout=120
                    )

                    response.raise_for_status()

                    result = response.json()

                    if result.get("error"):

                        st.error(result["error"])
                        st.session_state.result = None

                    elif not result.get("sql_query"):

                        st.warning("SQL generation needs clarification.")

                        st.markdown("### Explanation")
                        st.write(result.get("explanation", "No explanation provided."))

                        st.markdown("### Unresolved conditions")
                        st.write(result.get("conditions_applied", []))

                        st.session_state.result = None

                    else:

                        st.session_state.result = result

                        st.session_state.history.insert(0, {
                            "question": question,
                            "sql": result.get("sql_query", ""),
                            "time": datetime.now().strftime("%H:%M:%S")
                        })

                        st.success(
                            "SQL query generated successfully!"
                        )

                except requests.exceptions.Timeout:

                    st.error("Request timed out. Please try again.")

                except requests.exceptions.RequestException as e:

                    st.error(f"API connection failed: {e}")

                except ValueError:

                    st.error("Invalid JSON response from backend.")

    # =================================================
    # DISPLAY RESULTS
    # =================================================

    if st.session_state.result:

        result = st.session_state.result

        sql = result.get("sql_query", "")

        st.divider()

        st.markdown("### ✨ Generated Results")

        st.markdown("""
        <div class="success-label">
            ● QUERY GENERATED SUCCESSFULLY
        </div>
        """, unsafe_allow_html=True)

        st.markdown("#### Generated SQL")

        st.code(sql, language="sql")

        st.download_button(
            "⬇️ Download SQL",
            data=sql,
            file_name="generated_query.sql",
            mime="text/sql"
        )

        tab1, tab2, tab3 = st.tabs([
            "💡 Explanation",
            "🗂️ Tables Used",
            "🔍 Conditions"
        ])

        with tab1:

            st.markdown("#### Query Explanation")

            st.write(
                result.get(
                    "explanation",
                    "No explanation available."
                )
            )

        with tab2:

            st.markdown("#### Tables Referenced")

            tables = result.get("tables_used", [])

            if tables:

                for table in tables:
                    st.markdown(f"- `{table}`")

            else:
                st.info("No table information returned.")

        with tab3:

            st.markdown("#### Conditions Applied")

            conditions = result.get(
                "conditions_applied", []
            )

            if conditions:

                for condition in conditions:
                    st.markdown(f"- `{condition}`")

            else:
                st.info("No conditions returned.")

    st.divider()

    st.markdown("""
    <div style="text-align:center;color:#778198 !important;
    font-size:12px;">
        QueryAI · Built with Streamlit, Modal and Gemini
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# QUERY HISTORY
# =====================================================

elif page == "📚 Query History":

    st.title("📚 Query History")

    st.caption(
        "Previously generated SQL queries in this session."
    )

    if st.session_state.history:

        if st.button("🗑️ Clear History"):

            st.session_state.history = []
            st.session_state.result = None

            st.rerun()

        for index, item in enumerate(
            st.session_state.history
        ):

            with st.expander(
                f"Query {index + 1} | {item['time']} | "
                f"{item['question']}"
            ):

                st.code(
                    item["sql"],
                    language="sql"
                )

                st.download_button(
                    "Download this SQL",
                    data=item["sql"],
                    file_name=f"query_{index + 1}.sql",
                    mime="text/sql",
                    key=f"download_{index}"
                )

    else:

        st.info(
            "No queries generated yet. Start with SQL Generator."
        )


# =====================================================
# ABOUT
# =====================================================

elif page == "ℹ️ About":

    st.title("About QueryAI")

    st.markdown("""
    ### What is QueryAI?

    QueryAI converts natural language questions into SQL
    queries using a Large Language Model.

    ### Technology Stack

    - **Frontend:** Streamlit
    - **Backend:** FastAPI hosted on Modal
    - **LLM:** Gemini
    - **Communication:** HTTP POST / JSON

    ### How it works

    1. Enter your database schema.
    2. Ask a question in natural language.
    3. Streamlit sends your input to Modal.
    4. Gemini generates the SQL query.
    5. The result is displayed in the application.
    """)
