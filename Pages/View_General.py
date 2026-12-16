import streamlit as st 
from Personal_Expense_Tracker import PersonalExpenseTracker


st.title("View your General details ......")

if "pet" not in st.session_state:
    st.session_state.pet = PersonalExpenseTracker()

pet = st.session_state.pet


st.write("Click on View General button to see the General Details .....")
if st.button("View General Details"):
    for gen_id , value in pet.general_data.items():
        pet.display_general_details(gen_id)

        st.write(f"Name            : {value['Name']}")
        st.write(f"Initial Savings : {value['Savings']}")
        st.write(f"New Savings     : {value['New_Savings']}")
        st.divider()
    