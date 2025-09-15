import streamlit as st
from conn import sql_data

conn, cursor = sql_data()

def home_page():
    if not st.session_state.get("logged_in"):
        st.warning("Login required"); return

    user = st.session_state.username
    op = st.selectbox("Choose", ["Account Info", "Deposit", "Withdraw", "Check Balance"])
    cursor.execute("SELECT balance FROM users WHERE username=?", (user,))
    bal = cursor.fetchone()[0]

    if op == "Account Info":
        st.write(f"** Account:** {user}\n\n** Balance:** ₹{bal:.2f}")

    elif op == "Deposit":
        amt = st.number_input("Amount to deposit", min_value=1000)
        if st.button("Deposit"):
            cursor.execute("UPDATE users SET balance=? WHERE username=?", (bal+amt, user))
            conn.commit(); st.success(f"Deposited ₹{amt:.2f}")

    elif op == "Withdraw":
        amt = st.number_input("Amount to withdraw", min_value=0.0)
        if st.button("Withdraw"):
            if amt > bal:
                st.error("Insufficient funds")
            else:
                cursor.execute("UPDATE users SET balance=? WHERE username=?", (bal-amt, user))
                conn.commit(); st.success(f"Withdrew ₹{amt:.2f}")

    elif op == "Check Balance":
        st.info(f" Balance: ₹{bal:.2f}")
