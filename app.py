import pandas as pd
import streamlit as st

from main import load_expenses, save_expenses, total_by_category

st.title("Expense tracker")

expenses = load_expenses()

st.header("Add an expense")
with st.form("add", clear_on_submit=True):
    amount = st.number_input("Amount (€)", min_value=0.0, step=0.5, format="%.2f")
    category = st.text_input("Category (e.g. groceries, transport)")
    submitted = st.form_submit_button("Add")

if submitted:
    if amount <= 0:
        st.error("The amount must be positive.")
    elif not category.strip():
        st.error("Enter a category.")
    else:
        expenses.append({"amount": amount, "category": category.strip().lower()})
        save_expenses(expenses)
        st.success("Expense saved.")

st.header("Summary")
if expenses:
    totals = total_by_category(expenses)
    st.metric("Total", f"€{sum(totals.values()):.2f}")
    st.bar_chart(pd.Series(totals))
    st.dataframe(pd.DataFrame(expenses))
else:
    st.info("No expenses recorded.")
