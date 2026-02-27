import streamlit as st
import sqlite3
import google.generativeai as genai

# 1. Initialize Google API Key 
# Replace with your key: AIzaSy...
genai.configure(api_key="AIzaSyA19vHdpYlm9M-sm_Uz7DLPapozyBLF19o")

# 2. Function to get SQL query from Gemini
def get_gemini_response(question, prompt):
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content([prompt[0], question])
    return response.text.strip()

# 3. Function to execute SQL on the database
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows

# 4. Expert Prompt for the Model
prompt = [
    """
    You are an expert in converting English questions to SQL query!
    The database is named STUDENT with columns: NAME, CLASS, SECTION, MARKS.
    Example: 'How many students are in Data Science?' -> SELECT COUNT(*) FROM STUDENT WHERE CLASS='Data Science';
    Output only the SQL query without any markdown formatting or the word 'sql'.
    """
]

# 5. Streamlit UI
st.set_page_config(page_title="IntelliSQL")
st.header("IntelliSQL: Natural Language to SQL")

user_input = st.text_input("Ask a question about the students:", key="input")
if st.button("Generate & Query"):
    sql_query = get_gemini_response(user_input, prompt)
    # Display the generated SQL for transparency
    st.code(sql_query, language='sql') 
    
    results = read_sql_query(sql_query, "student.db")
    st.subheader("Query Results:")
    for row in results:
        st.write(row)