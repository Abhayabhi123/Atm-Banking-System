import streamlit as st
from stutils import init_session
from stlogin import login_page
from stregister import registration_page
from dashboard import home_page
from welcomepage import welcome_page 
from conn import sql_data

conn, cursor = sql_data()


def main():
    init_session()
    st.sidebar.title("ATM Navigation")
    


    page = st.sidebar.radio("Go to", ["Welcome", "Login", "Register","Dashboard"])

    if page == "Welcome":
        welcome_page()
    elif page == "Login":
        login_page()
    elif page == "Register":
        registration_page()
    elif page == "Dashboard":
        home_page()
        

if __name__ == "__main__":
    main()