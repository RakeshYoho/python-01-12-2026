import streamlit as st
from PIL import Image

st.set_page_config(page_title="Employee Analysis", layout="wide")
st.title("Employee Data Analysis")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Average Salary by Department")
    st.image(Image.open("reports/figures/01_bar_avg_salary_by_dept.png"))
    st.caption("Insight: Department X has the highest average salary.")

with col2:
    st.subheader("Experience vs Salary")
    st.image(Image.open("reports/figures/03_scatter_experience_vs_salary.png"))
    st.caption("Insight: Salary rises with experience.")
