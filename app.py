# import streamlit as st
# import pandas as pd

# from schema import get_schema
# from llm import generate_sql
# from validator import validate
# from database import get_connection

# st.title("Ask Your Database")

# question = st.text_input("Ask in English")

# if st.button("Search"):

#     schema = get_schema()

#     sql = generate_sql(question, schema)

#     st.code(sql, language="sql")

#     if validate(sql):

#         conn = get_connection()

#         df = pd.read_sql(sql, conn)

#         st.dataframe(df)

#         conn.close()

#     else:

#         st.error("Unsafe SQL generated.")



import streamlit as st
import pandas as pd

from schema import get_schema
from llm import generate_sql
from validator import validate
from query_executor import execute

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="SQL Chatbot",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.block-container {
    padding-top: 2rem;
}

.stChatMessage {
    border-radius: 15px;
}

h1 {
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.title("🤖 Employee Database Assistant")
st.caption("Ask questions in plain English and get instant answers.")

# -----------------------------
# Session State
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.header("Examples")

    st.write("""
- Show all employees
- Highest salary
- Employees in HR
- Average salary by department
- Top 5 highest paid employees
- Count employees in each department
""")

    st.divider()

    if st.button("Clear Chat"):
        st.session_state.history = []
        st.rerun()

# -----------------------------
# Chat Input
# -----------------------------
question = st.chat_input("Ask your database...")

if question:

    # User message
    st.session_state.history.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.spinner("Thinking..."):

        schema = get_schema()

        sql = generate_sql(question, schema)

    if validate(sql):

        try:

            rows = execute(sql)

            df = pd.DataFrame(rows)

            st.session_state.history.append(
                {
                    "role": "assistant",
                    "question": question,
                    "sql": sql,
                    "data": df
                }
            )

        except Exception as e:

            st.session_state.history.append(
                {
                    "role": "assistant",
                    "question": question,
                    "sql": sql,
                    "error": str(e)
                }
            )

    else:

        st.session_state.history.append(
            {
                "role": "assistant",
                "question": question,
                "sql": sql,
                "error": "Unsafe SQL detected."
            }
        )

# -----------------------------
# Display Chat History
# -----------------------------
for idx, msg in enumerate(st.session_state.history):

    if msg["role"] == "user":

        with st.chat_message("user"):
            st.write(msg["content"])

    else:

        with st.chat_message("assistant"):

            if "error" in msg:

                st.error(msg["error"])

                with st.expander("Generated SQL"):
                    st.code(msg["sql"], language="sql")

            else:

                st.success(f"Found {len(msg['data'])} record(s).")

                st.dataframe(
                    msg["data"],
                    use_container_width=True,
                    hide_index=True
                )

                with st.expander("Generated SQL"):
                    st.code(msg["sql"], language="sql")

                csv = msg["data"].to_csv(index=False).encode()

                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name=f"result_{idx}.csv",
                    mime="text/csv",
                    key=f"download_button_{idx}"
                )