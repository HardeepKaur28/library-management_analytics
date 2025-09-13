from database import get_db_connection
import pandas as pd
from datetime import datetime

# Core analytics query functions

def get_book_popularity():
    db = get_db_connection()
    query = """
        SELECT b.book_title, b.category, COUNT(i.issued_id) AS times_issued
        FROM books b
        LEFT JOIN issued_status i ON b.isbn = i.issued_book_isbn
        GROUP BY b.book_title, b.category
        ORDER BY times_issued DESC;
    """
    return db.execute_query(query)

def get_category_performance():
    db = get_db_connection()
    query = """
        SELECT b.category, COUNT(i.issued_id) AS issues, AVG(b.rental_price) AS avg_rental_price,
               SUM(b.rental_price) AS potential_revenue
        FROM books b
        LEFT JOIN issued_status i ON b.isbn = i.issued_book_isbn
        GROUP BY b.category
        ORDER BY issues DESC;
    """
    return db.execute_query(query)


def get_member_activity():
    db = get_db_connection()
    query = """
        SELECT m.member_id, m.member_name, m.reg_date,
               COUNT(i.issued_id) AS books_issued
        FROM members m
        LEFT JOIN issued_status i ON m.member_id = i.issued_member_id
        GROUP BY m.member_id, m.member_name, m.reg_date
        ORDER BY books_issued DESC;
    """
    return db.execute_query(query)


def get_monthly_issues():
    db = get_db_connection()
    query = """
        SELECT DATE_FORMAT(issued_date, '%Y-%m') AS month,
               COUNT(*) AS issues
        FROM issued_status
        GROUP BY month
        ORDER BY month;
    """
    return db.execute_query(query)


def get_overdue_estimate(assumed_days=30):
    db = get_db_connection()
    # Overdue: issued but not returned within assumed_days
    query = f"""
        SELECT i.issued_id, i.issued_book_name, i.issued_member_id, i.issued_date,
               DATEDIFF(CURDATE(), i.issued_date) AS days_since_issue,
               CASE WHEN r.return_date IS NULL AND DATEDIFF(CURDATE(), i.issued_date) > {assumed_days} THEN 'Overdue'
                    WHEN r.return_date IS NULL THEN 'Open'
                    ELSE 'Returned' END AS status
        FROM issued_status i
        LEFT JOIN return_status r ON i.issued_id = r.issued_id;
    """
    df = db.execute_query(query)
    if df is not None:
        df['overdue_flag'] = (df['status'] == 'Overdue').astype(int)
    return df


def get_employee_issue_performance():
    db = get_db_connection()
    query = """
        SELECT e.emp_id, e.emp_name, e.position, COUNT(i.issued_id) AS issues_handled
        FROM employees e
        LEFT JOIN issued_status i ON e.emp_id = i.issued_emp_id
        GROUP BY e.emp_id, e.emp_name, e.position
        ORDER BY issues_handled DESC;
    """
    return db.execute_query(query)


def get_branch_activity():
    db = get_db_connection()
    query = """
        SELECT b.branch_id, b.branch_address, COUNT(i.issued_id) AS total_issues
        FROM branch b
        LEFT JOIN employees e ON b.branch_id = e.branch_id
        LEFT JOIN issued_status i ON e.emp_id = i.issued_emp_id
        GROUP BY b.branch_id, b.branch_address
        ORDER BY total_issues DESC;
    """
    return db.execute_query(query)


def compute_kpis():
    book_popularity = get_book_popularity()
    member_activity = get_member_activity()
    monthly = get_monthly_issues()
    overdue = get_overdue_estimate()

    kpis = {}
    if book_popularity is not None:
        kpis['total_books'] = len(book_popularity)
    if member_activity is not None:
        kpis['active_members'] = (member_activity['books_issued'] > 0).sum()
    if monthly is not None:
        kpis['total_issues'] = monthly['issues'].sum()
    if overdue is not None:
        kpis['open_loans'] = (overdue['status'] == 'Open').sum()
        kpis['overdue_loans'] = (overdue['status'] == 'Overdue').sum()
    return kpis
