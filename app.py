from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3

import google.generativeai as genai

# /Users/akashagarwal/.pyenv/versions/gen-ai/bin/streamlit run app.py

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(question,prompt):
    model=genai.GenerativeModel('gemini-2.0-pro-exp')
    response=model.generate_content([prompt[0],question])
    return response.text

def read_sql_query(sql,db):
    conn=sqlite3.connect(db)
    cur=conn.cursor()
    cur.execute(sql)
    rows=cur.fetchall()
    conn.commit()
    conn.close()
    for row in rows:
        print(row)
    return rows


prompt=[
    """
    You are an expert in converting English questions to SQL query!
    Also you are expert in retail domain, you will be asked to generate sql query for some order, store related data.
    You can use 2 tables i.e. ORDERS(Order_ID VARCHAR(25),Product_name VARCHAR(25),qty INT,rate INT,Store_ID int)
    and STORE(Store_ID INT,Store_Name VARCHAR(50),Location VARCHAR(100)).
    Don't use any other table.
    Also make sure answer should have only sql query which is executable on sqlite directly without any changes in it,
    don't provide any explanation of query.
    -- Make sure answer should not start or end with character like ' ```sql '
    """
]

st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gemini App To Retrieve SQL Data")

question = st.text_input("Input: ",key="input")

submit=st.button("Ask the question")

if submit:
    response=get_gemini_response(question,prompt).replace('```sql','').replace('```','')
    print(response)
    response=read_sql_query(response,"retail.db")
    st.subheader("The Response is")
    for row in response:
        st.header(row)