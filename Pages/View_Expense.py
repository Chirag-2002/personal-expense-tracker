import streamlit as st 
from Personal_Expense_Tracker import PersonalExpenseTracker

st.title("View your Expense details ......")

if "pet" not in st.session_state:
    st.session_state.pet = PersonalExpenseTracker()

pet = st.session_state.pet


st.write("Click on View Expense button to see the Expense Details .....")
if st.button("View Expense "):
    for value in pet.expense_data.values():
        st.write(f"Expense Type   : {value['Exp_type']}")
        st.write(f"Expense Amount : ₹{value['Exp_amt']}")
        st.write(f"Date           : {value['Date']}")
        st.divider()
