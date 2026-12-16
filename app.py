import streamlit as st

st.set_page_config(page_title="PERSONAL EXPENSE TRACKER" , layout = "wide")

Add_General = st.Page(
    "Pages/Add_General.py",
    title = "Add General Details"
)

Add_Expense = st.Page(
    "Pages/Add_Expense.py",
    title = "Add Expense"
)

View_Expense = st.Page(
    "Pages/View_Expense.py",
    title = "View Expense"
)

View_General = st.Page(
    "Pages/View_General.py",
    title = "View General Details"
)

analytics = st.Page(
    "Pages/Analytics.py",
    title = "Analytics"
)

download = st.Page(
    "Pages/Download.py",
    title = "Export Data"
)

pg = st.navigation(
    [Add_General , Add_Expense , View_Expense , View_General , analytics , download],
    position = "sidebar"
)

pg.run()