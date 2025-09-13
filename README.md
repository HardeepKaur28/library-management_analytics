# � Library Management System – Data Analytics & Dashboard

This project transforms a classic MySQL Library Management schema into a modern data analytics and visualization showcase. It features:

- Relational data modeling (MySQL, ERD)
- SQL querying for business insights
- Python-powered analytics (KPIs, trends, member engagement)
- Interactive dashboard (Streamlit, Plotly)

---

## � Features at a Glance

| Area                | What You'll Find Here          |
| ------------------- | ------------------------------ |
| Data Modeling       | `Create_tables.sql`, ERD image |
| Data Seeding        | `insert_sample_data.sql`       |
| SQL Analytics       | `queries_tasks_1_to_10.sql`    |
| Python DB Layer     | `database.py`                  |
| Analytics Functions | `analytics.py`                 |
| Dashboard UI        | `dashboard_app.py`             |
| Visuals             | ERD, dashboard screenshots     |

---

## 🗂️ Database Design & ERD

![Library Management ERD](images/Library_Management_ERD.png)

**Core Tables:**

- `books`: Catalog with categories, authors, rental pricing
- `members`: Library patrons & registration dates
- `employees`: Staff handling issuance
- `branch`: Physical branch metadata
- `issued_status`: Issuance (fact table)
- `return_status`: Returns (fact extension)

---

## � Dashboard & Analytics

**Key Views:**

1. Overview KPIs (books, members, issues, open/overdue loans)
2. Book Popularity (issuance frequency)
3. Category Performance (issues, revenue proxy)
4. Member Activity (engagement ranking)
5. Monthly Trends (time series)
6. Overdue Analysis (dynamic loan period)
7. Employee & Branch Performance
8. Raw Table Explorer

**Sample Screenshots:**

### Dashboard Home

![Dashboard Home](images/dashboard_home.png)

### Book Popularity

![Book Popularity](images/book_popularity.png)

### Overdue Analysis

![Overdue Analysis](images/overdue_analysis.png)

---

## 🧮 KPI Logic

| KPI            | Definition                                                                         |
| -------------- | ---------------------------------------------------------------------------------- |
| Total Books    | Distinct rows in `books`                                                           |
| Active Members | Members with ≥1 issuance record                                                    |
| Total Issues   | COUNT rows in `issued_status`                                                      |
| Open Loans     | Issued rows with no matching `return_status`                                       |
| Overdue Loans  | Open loans where `DATEDIFF(CURDATE(), issued_date)` > selected assumed loan period |

---

## ⚙️ Setup Instructions

1. **MySQL Schema & Sample Data**

   - Run in MySQL CLI or Workbench:

   ```sql
   SOURCE Create_tables.sql;
   SOURCE insert_sample_data.sql;
   ```

   - Make sure the database name matches: `Library_Management_System`.

2. **Python Environment (Windows PowerShell)**

   ```powershell
   python -m venv .venv
   ./.venv/Scripts/Activate.ps1
   pip install -r requirements.txt
   ```

3. **Launch Dashboard**
   ```powershell
   streamlit run dashboard_app.py
   ```
   Open: http://localhost:8501

---

## 🔧 Configuration

Default MySQL credentials are set in `database.py`. Update:

```python
DatabaseConnection(host="localhost", user="root", password="<your_password>")
```

---

## 🧪 How to Validate Functionality

| Action                            | Expected Outcome                                |
| --------------------------------- | ----------------------------------------------- |
| Change assumed loan period slider | Overdue counts recompute live                   |
| Insert a new issuance in MySQL    | Appears in Book Popularity & KPIs after refresh |
| Insert a return row               | Loan status shifts from Open → Returned         |
| Add new category books            | Category charts rebalance                       |

---

## 🖼️ Dashboard & Analytics Screenshots

### Dashboard Home

![Dashboard Home](images/dashboard_home.png)

### Book Popularity

![Book Popularity](images/members.png)

### members activity

![active members](images/member_activity.png)

---
