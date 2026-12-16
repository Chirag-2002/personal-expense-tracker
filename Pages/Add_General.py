import streamlit as st 
from Personal_Expense_Tracker import PersonalExpenseTracker

st.title("Add your personal details ......")

if "pet" not in st.session_state:
    st.session_state.pet = PersonalExpenseTracker()

pet = st.session_state.pet



gen_id = st.number_input("Enter the serial number to track your details (E.g. 1 ,2 ,or 101 , etc")
name = st.text_input("Enter your name : ")
savings = st.number_input("Enter your savings : ")
if st.button("Add") : 
    pet.add_general_details(int(gen_id) , name , savings)
    st.write("Data Added Successfully")

