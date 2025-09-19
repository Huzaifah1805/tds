import streamlit as st

st.title("Salary TDS Calculator 💸")
st.write("Calculates TDS based on the New Tax Regime (FY 2023-24)")

annual_salary = st.number_input("Enter Your Annual Salary (in ₹)", min_value=0.0, step=5000.0)

def calculate_tds(salary):
    taxable_income = max(0, salary - 50000)
    tax = 0

    if taxable_income <= 300000:
        tax = 0
    elif taxable_income <= 600000:
        tax = (taxable_income - 300000) * 0.05
    elif taxable_income <= 900000:
        tax = 15000 + (taxable_income - 600000) * 0.10
    elif taxable_income <= 1200000:
        tax = 15000 + 30000 + (taxable_income - 900000) * 0.15
    elif taxable_income <= 1500000:
        tax = 15000 + 30000 + 45000 + (taxable_income - 1200000) * 0.20
    else:
        tax = 15000 + 30000 + 45000 + 60000 + (taxable_income - 1500000) * 0.30

    cess = tax * 0.04
    total_tds = tax + cess

    return {
        "taxable_income": taxable_income,
        "income_tax": tax,
        "cess": cess,
        "total_tds": total_tds,
    }

if st.button("Calculate TDS"):
    if annual_salary > 0:
        tds_details = calculate_tds(annual_salary)
        
        st.success(f"**Taxable Income:** ₹{tds_details['taxable_income']:,.2f}")
        st.info(f"**Income Tax:** ₹{tds_details['income_tax']:,.2f}")
        st.info(f"**Health & Education Cess (4%):** ₹{tds_details['cess']:,.2f}")
        st.success(f"**Total TDS Payable:** ₹{tds_details['total_tds']:,.2f}")
    else:
        st.warning("Please enter a valid annual salary.")