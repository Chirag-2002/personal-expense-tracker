import streamlit as st 
from Personal_Expense_Tracker import PersonalExpenseTracker
import plotly.express as px
import matplotlib.pyplot as plt

if "pet" not in st.session_state:
    st.session_state.pet = PersonalExpenseTracker()

pet = st.session_state.pet

st.title("PERSONAL EXPENSE TRACKER")
for gen_id ,value in pet.general_data.items():
    st.write(f"Welcome {value['Name']} ! Here's your financial overview.")

col1 , col2 = st.columns(2)
with col1 :
    total_expense = 0
    for value in pet.expense_data.values():
        total_expense+=value["Exp_amt"]
    st.metric(
            label = "Expense Amount",
            value = f"{total_expense}"
        )

with col2 :
    for gen_id , value in pet.general_data.items():
        pet.display_general_details(gen_id)
        st.metric(
            label = "Initial Savings",
            value = f"{value['Savings']}"
        )

with col1 : 
    for gen_id , value in pet.general_data.items():
        pet.display_general_details(gen_id)
        st.metric(
            label = "New Savings",
            value = f"{value['New_Savings']}"
        )

with col2 :
    total_expense_count = len(pet.expense_data)
    st.metric(
        label = "Total Expense Count",
        value = f"{total_expense_count}"
    )


col1 , col2 = st.columns(2)
with col1:
    st.subheader('Expense By type')
    df = pet.download_to_csv()
    fig = px.bar(x = df["Exp_type"] , y = df["Exp_amt"] ,
                 title = "Expense By type" , 
                 labels = {"x": "Expense Category" , 
                           "y" : "Expense Amount"})
    fig.update_layout(
        xaxis_title = "Exp type",
        yaxis_title = "Exp amt"
    )
    st.plotly_chart(fig)
with col2:
    st.subheader("Date wise Expense")
    fig = px.line(x = df["Date"] , y = df["Exp_amt"] ,
                 title = "Date wise Expense" , 
                 labels = {"x": "Date" , 
                           "y" : "Expense Amount"})
    fig.update_layout(
        xaxis_title = "Date",
        yaxis_title = "Exp amt"
    )
    st.plotly_chart(fig)
