import streamlit as st
from bank import Bank

st.title("Bank Management System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Create Account",
        "Deposit",
        "Withdraw",
        "View Details",
        "Delete Account"
    ]
)

if menu=="Create Account":

    st.header("Create Account")

    name=st.text_input("Name")
    age=st.number_input("Age",18,100)
    email=st.text_input("Email")
    pin=st.text_input("PIN",type="password")

    if st.button("Create"):

        acc=Bank.create_account(name,age,email,pin)

        st.success(f"Account Created Successfully \nAccount Number: {acc}")


elif menu=="Deposit":

    st.header("Deposit Money")

    acc=st.text_input("Account Number")
    pin=st.text_input("PIN",type="password")
    amount=st.number_input("Amount",0)

    if st.button("Deposit"):

        status,msg=Bank.deposit(acc,pin,amount)

        if status:
            st.success(f"New Balance: {msg}")
        else:
            st.error(msg)


elif menu=="Withdraw":

    st.header("Withdraw Money")

    acc=st.text_input("Account Number")
    pin=st.text_input("PIN",type="password")
    amount=st.number_input("Amount",0)

    if st.button("Withdraw"):

        status,msg=Bank.withdraw(acc,pin,amount)

        if status:
            st.success(f"New Balance: {msg}")
        else:
            st.error(msg)


elif menu=="View Details":

    st.header("Account Details")

    acc=st.text_input("Account Number")
    pin=st.text_input("PIN",type="password")

    if st.button("View"):

        user,_=Bank.find_user(acc,pin)

        if user:
            st.json(user)
        else:
            st.error("User not found")


elif menu=="Delete Account":

    st.header("Delete Account")

    acc=st.text_input("Account Number")
    pin=st.text_input("PIN",type="password")

    if st.button("Delete"):

        if Bank.delete_account(acc,pin):
            st.success("Account deleted")
        else:
            st.error("User not found")