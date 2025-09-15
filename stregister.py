import streamlit as st
from conn import sql_data

conn, cursor = sql_data()

def registration_page():
    st.title("Register")
    username = st.text_input("Account Number")
    password = st.text_input("Password", type="password")
    confirm = st.text_input("Confirm Password", type="password")

    if st.button("Register"):
        if password != confirm:
            st.error("Passwords don't match")
        else:
            try:
                cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
                conn.commit()
                st.success("Registered successfully! Go to Login.")
            except:
                st.error("User already exists.")
