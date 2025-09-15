import streamlit as st
from conn import sql_data

conn, cursor = sql_data()

def login_page():
    st.title("Login")
    username = st.text_input("Account Number")
    password = st.text_input("Password", type="password")
    

    if st.button("Login"):
        cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = cursor.fetchone()

        if user:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("Logged in! Go to Dashboard.")
        else:
            st.error("Invalid credentials")
