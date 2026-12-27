# Text-to-SQL Intelligence Agent

An AI-powered application that converts natural language questions into SQL queries using Large Language Models (LLMs). It analyzes the user's request, understands the database schema, identifies ambiguity, and generates structured SQL responses with explanations.

**Live Demo:** https://text-to-sql-generator-raviguna901.streamlit.app/

**Backend API:** https://ravikira901--text-to-sql.us-east.modal.run

---

## 1. Project Overview

Writing SQL queries requires knowledge of SQL syntax, database tables, relationships, and query conditions.

The **Text-to-SQL Intelligence Agent** simplifies this process by allowing users to interact with databases using natural language.

Users can enter questions such as:

- Show all employees older than 25.
- Find the average salary in each department.
- Display employee names along with their department names.

The application processes the question and generates the corresponding SQL query.

Unlike a basic text-to-SQL converter, this project also includes request analysis and ambiguity detection. If a request is unclear, the system asks for clarification instead of generating potentially incorrect SQL.

## 2. Key Features

- **Natural Language to SQL:** Converts plain-English questions into SQL queries.
- **Schema-Aware Generation:** Uses the provided database schema to understand tables and columns.
- **Intent Analysis:** Identifies what the user wants to retrieve or analyze.
- **Ambiguity Detection:** Detects unclear conditions and requests clarification.
- **SQL Explanation:** Provides an explanation of the generated query.
- **Table Identification:** Identifies the tables used in the generated query.
- **Condition Analysis:** Extracts and reports conditions applied to the query.
- **Cloud Deployment:** Provides a publicly accessible Streamlit application backed by a Modal-hosted API.

## 3. System Architecture

The project follows a frontend-backend architecture.

```text
             User
              |
              v
      Streamlit Frontend
          (app.py)
              |
              | HTTP POST Request
              v
       Modal Cloud Backend
          (main.py)
              |
              v
       Request Analysis
              |
      +-------+--------+
      |       |        |
      v       v        v
    Intent  Schema  Ambiguity
   Analysis Analysis Detection
      |       |        |
      +-------+--------+
              |
              v
       Request Routing
              |
       +------+------+
       |             |
       v             v
   Clear Request   Ambiguous Request
       |             |
       v             v
   SQL Generation  Clarification
       |             |
       +------+------+
              |
              v
       Structured Response
              |
              v
       Streamlit Frontend
              |
              v
          User Output
```

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Interactive web application |
| LangChain | LLM application orchestration |
| Google Gemini | Natural language understanding and SQL generation |
| Pydantic | Structured output validation |
| FastAPI | Backend API |
| Modal | Cloud deployment and API hosting |
| Requests | HTTP communication between frontend and backend |
| Git & GitHub | Version control and source code management |

## 5. Project Structure

```text
text-to-sql-generator/
│
├── app.py
│   └── Streamlit frontend
│
├── main.py
│   └── FastAPI backend and Modal deployment
│
├── requirements.txt
│   └── Project dependencies
│
├── Text_to_SQL_Intelligence_Agent_ipynb.ipynb
│   └── Development and experimentation notebook
│
├── .gitignore
│   └── Files excluded from Git tracking
│
└── README.md
    └── Project documentation
```

## 6. How It Works

### Step 1: User Input

The user enters a natural language question and provides the relevant database schema through the application.

Example:

```text
Show all employees older than 25.
```

### Step 2: Frontend Processing

The Streamlit application collects the user's input and sends an HTTP POST request to the backend API using Python's Requests library.

### Step 3: Backend Analysis

The backend processes the request using LangChain and Google Gemini.

The analysis includes:

- Understanding the user's intent.
- Identifying relevant database tables and columns.
- Detecting ambiguous conditions.
- Extracting query conditions.

### Step 4: Request Routing

The application determines whether the request is sufficiently clear.

- If the request is clear, it proceeds to SQL generation.
- If the request is ambiguous, it returns a clarification response.

### Step 5: SQL Generation

For clear requests, the LLM generates SQL and returns structured information.

### Step 6: Display Results

The Streamlit frontend displays the response, including:

- Generated SQL query.
- Explanation.
- Tables used.
- Conditions applied.

For ambiguous requests, it displays the explanation and unresolved conditions instead.

## 7. Example Outputs

### Example 1: Simple SQL Query

**Input:**

```text
Show all employees older than 25.
```

**Generated SQL:**

```sql
SELECT *
FROM employees
WHERE age > 25;
```

### Example 2: JOIN Query

**Input:**

```text
Show employee names along with their department names.
```

**Generated SQL:**

```sql
SELECT
    T1.name,
    T2.department_name
FROM employees AS T1
JOIN departments AS T2
    ON T1.department_id = T2.department_id;
```

### Example 3: Aggregation Query

**Input:**

```text
Find the average salary for each department.
```

**Generated SQL:**

```sql
SELECT
    department,
    AVG(salary) AS average_salary
FROM employees
GROUP BY department;
```

### Example 4: Ambiguous Request

**Input:**

```text
Show employees with high salaries.
```

**Expected Behavior:**

The system identifies that "high salaries" is subjective and requires a numerical threshold or other criteria.

Instead of generating an arbitrary SQL condition, it requests clarification.

## 8. Installation and Local Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key.
- Modal account.

### Step 1: Clone the Repository

```bash
git clone https://github.com/raviguna901/text-to-sql-generator.git
```

Navigate into the project directory:

```bash
cd text-to-sql-generator
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Credentials

Configure your Google Gemini API key as a Modal Secret named:

```text
google-api-secret
```

The backend reads the API key from the environment variable:

```python
os.getenv("GOOGLE_API_KEY")
```

Never commit API keys or other credentials to GitHub.

### Step 5: Run the Frontend

```bash
streamlit run app.py
```

The frontend will open locally in your browser.

**Note:** The deployed frontend uses the Modal backend endpoint. For local development, ensure the backend URL configured in `app.py` points to an active backend.

## 9. API Information

The backend exposes an HTTP POST endpoint.

**Endpoint:**

```text
https://ravikira901--text-to-sql.us-east.modal.run
```

**Method:**

```text
POST
```

**Example Request:**

```json
{
  "schema": "employees(id, name, age, salary, department_id)",
  "question": "Show employees older than 25"
}
```

**Example Response Structure:**

```json
{
  "sql_query": "SELECT * FROM employees WHERE age > 25",
  "explanation": "Retrieves employees whose age is greater than 25.",
  "tables_used": ["employees"],
  "conditions_applied": ["age > 25"]
}
```

The response is illustrative; actual output depends on the supplied schema and question.

## 10. Deployment

The project uses separate deployment services for its frontend and backend.

| Component | Platform |
|---|---|
| Frontend | Streamlit Community Cloud |
| Backend API | Modal |
| Source Code | GitHub |

**Frontend:**  
https://text-to-sql-generator-raviguna901.streamlit.app/

**Backend:**  
https://ravikira901--text-to-sql.us-east.modal.run

This separation allows the frontend and backend to be maintained and deployed independently.

## 11. Important Notes and Limitations

- SQL generation depends on the accuracy and completeness of the supplied database schema.
- Ambiguous natural language requests may require additional clarification.
- LLM-generated SQL should be reviewed before execution.
- The current application generates SQL queries; it should not be assumed to execute them against a live database.
- Query correctness depends on the database structure, relationships, and user input.
- API availability depends on the deployed backend and its configured credentials.

## 12. Future Enhancements

Potential improvements include:

- Integration with live databases such as PostgreSQL and MySQL.
- SQL query execution and result visualization.
- Support for additional SQL dialects.
- Query validation and error correction.
- Conversation history and follow-up questions.
- Query optimization and performance recommendations.
- Database connection management.

## 13. What I Learned

Through this project, I explored:

- Building LLM-powered applications.
- Natural language to SQL generation.
- LangChain chains and structured outputs.
- Prompt engineering and ambiguity detection.
- Pydantic-based response validation.
- FastAPI backend development.
- Frontend-backend integration using REST APIs.
- Cloud deployment using Modal and Streamlit.
- Version control using Git and GitHub.

## 14. Author

**Ravikiran**

B.Tech – Computer Science and Engineering (Data Science)

GitHub: https://github.com/raviguna901

---

**If you find this project useful, consider giving the repository a star!**
