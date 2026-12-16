import streamlit as st 
from Personal_Expense_Tracker import PersonalExpenseTracker


st.title("Download Expense Data into CSV ......")

if "pet" not in st.session_state:
    st.session_state.pet = PersonalExpenseTracker()

pet = st.session_state.pet

st.write("Click on Download button to download the Expense data into csv .....")
if st.button("Download"):
    pet.download_to_csv()
    st.write("File is downloaded successfully !")