import streamlit as st
import plotly.express as px
import pandas as pd
from analytics import (
    get_book_popularity,
    get_category_performance,
    get_member_activity,
    get_monthly_issues,
    get_overdue_estimate,
    get_employee_issue_performance,
    get_branch_activity,
    compute_kpis
)
from database import get_db_connection

st.set_page_config(page_title="Library Analytics Dashboard", layout="wide")

st.title("📊 Library Data Analytics Dashboard")
st.markdown("Gain insights into library operations: usage, member engagement, employee performance, and more.")

# Sidebar configuration
st.sidebar.header("Configuration")
assumed_days = st.sidebar.slider("Assumed Loan Period (days)", min_value=7, max_value=60, value=30)
view = st.sidebar.selectbox("Select View", [
    "Overview KPIs", "Book Popularity", "Categories", "Members", "Monthly Trends",
    "Overdue Analysis", "Employee Performance", "Branch Activity", "Raw Tables"
])

# Overview KPIs
if view == "Overview KPIs":
    kpis = compute_kpis()
    cols = st.columns(5)
    cols[0].metric("Total Books (Distinct Titles)", kpis.get('total_books', '–'))
    cols[1].metric("Active Members", kpis.get('active_members', '–'))
    cols[2].metric("Total Issues", kpis.get('total_issues', '–'))
    cols[3].metric("Open Loans", kpis.get('open_loans', '–'))
    cols[4].metric("Overdue Loans", kpis.get('overdue_loans', '–'))
    st.markdown("---")
    st.subheader("Top 10 Most Issued Books")
    bp = get_book_popularity()
    if bp is not None and not bp.empty:
        top10 = bp.head(10)
        fig = px.bar(top10, x='book_title', y='times_issued', color='category', title='Most Popular Books')
        fig.update_layout(xaxis_tickangle=-45, height=500)
        st.plotly_chart(fig, use_container_width=True)

elif view == "Book Popularity":
    st.subheader("Book Popularity & Issuance")
    bp = get_book_popularity()
    if bp is not None:
        st.dataframe(bp)
        fig = px.bar(bp.head(25), x='book_title', y='times_issued', color='category', title='Top 25 Books')
        fig.update_layout(xaxis_tickangle=-45, height=650)
        st.plotly_chart(fig, use_container_width=True)

elif view == "Categories":
    st.subheader("Category Performance")
    cp = get_category_performance()
    if cp is not None:
        st.dataframe(cp)
        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.bar(cp, x='category', y='issues', title='Issues by Category')
            st.plotly_chart(fig1, use_container_width=True)
        with col2:
            fig2 = px.pie(cp, names='category', values='potential_revenue', title='Potential Revenue Distribution')
            st.plotly_chart(fig2, use_container_width=True)

elif view == "Members":
    st.subheader("Member Activity")
    ma = get_member_activity()
    if ma is not None:
        st.dataframe(ma)
        fig = px.bar(ma.sort_values('books_issued', ascending=False).head(15), 
                     x='member_name', y='books_issued', title='Top 15 Members by Issues')
        st.plotly_chart(fig, use_container_width=True)

elif view == "Monthly Trends":
    st.subheader("Monthly Issue Trends")
    mi = get_monthly_issues()
    if mi is not None:
        st.dataframe(mi)
        fig = px.line(mi, x='month', y='issues', markers=True, title='Issues Over Time')
        st.plotly_chart(fig, use_container_width=True)

elif view == "Overdue Analysis":
    st.subheader("Overdue & Open Loans (Assumed Loan Period)")
    od = get_overdue_estimate(assumed_days=assumed_days)
    if od is not None:
        st.dataframe(od)
        status_counts = od['status'].value_counts().reset_index()
        status_counts.columns = ['status', 'count']
        fig = px.pie(status_counts, names='status', values='count', title='Loan Status Distribution')
        st.plotly_chart(fig, use_container_width=True)

elif view == "Employee Performance":
    st.subheader("Employee Issue Handling Performance")
    ep = get_employee_issue_performance()
    if ep is not None:
        st.dataframe(ep)
        fig = px.bar(ep, x='emp_name', y='issues_handled', color='position', title='Issues Handled by Employees')
        st.plotly_chart(fig, use_container_width=True)

elif view == "Branch Activity":
    st.subheader("Branch Activity")
    ba = get_branch_activity()
    if ba is not None:
        st.dataframe(ba)
        fig = px.bar(ba, x='branch_id', y='total_issues', title='Issues per Branch')
        st.plotly_chart(fig, use_container_width=True)

elif view == "Raw Tables":
    st.subheader("Raw Table Explorer")
    db = get_db_connection()
    tables = st.multiselect("Select tables to view", ['members', 'books', 'employees', 'branch', 'issued_status', 'return_status'])
    for table in tables:
        st.markdown(f"### {table}")
        df = db.execute_query(f"SELECT * FROM {table}")
        if df is not None:
            st.dataframe(df)

st.sidebar.markdown("---")
st.sidebar.info("Adjust the loan period to see how overdue classification changes.")
