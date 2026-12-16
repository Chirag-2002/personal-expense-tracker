import streamlit as st 
from Personal_Expense_Tracker import PersonalExpenseTracker

st.title("Add your Expense details ......")


if "pet" not in st.session_state:
    st.session_state.pet = PersonalExpenseTracker()

pet = st.session_state.pet


Exp_id = st.text_input("Enter the serial number to track your expense (E.g. 1 ,2 ,or 101 , etc) : ")
Exp_type = st.text_input("Enter the type of Expenses (E.g. Food , Travel ,etc) : ")
Exp_amt = st.number_input("Enter the Expense amount : ")
date = st.date_input("Enter the date when the expense happen :")

if st.button("Add Expense"):
    pet.add_expense(Exp_id , Exp_type , Exp_amt , date)
    st.write("Expense is added successfully")