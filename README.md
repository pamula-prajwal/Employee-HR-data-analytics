# Employee HR Analytics Dashboard

An end-to-end HR Analytics project designed to identify why employees are leaving, analyze attrition patterns, and present data-backed recommendations using Python, SQL, and an interactive Streamlit dashboard.

---

## 📂 Project Structure

```text
HR-Analytics-Project/
│
├── Dataset/
│   ├── hr_employee_attrition_raw.csv     # Original dataset (IBM HR Attrition)
│   └── hr_employee_attrition_clean.csv   # Post-cleaning dataset with engineered columns
│
├── SQL/
│   ├── create_schema.sql                 # SQL DDL schemas for table definition
│   ├── hr_queries.sql                    # Diagnostic queries for database execution
│   └── setup_sqlite_db.py                # Local SQLite creator and query execution runner
│
├── Python/
│   ├── data_cleaning.py                  # Preprocessing script (nulls, duplicates, age-binning)
│   └── eda.py                            # Exploratory Data Analysis & visual outputs
│
├── Dashboard/
│   └── app.py                            # Streamlit premium BI interactive web app
│
├── Reports/
│   └── business_insights_report.md       # Full executive summary and strategic plan
│
├── Images/
│   # Automatically generated EDA charts (salary/age curves, correlation heatmap, etc.)
│
└── README.md                             # Project overview and quickstart documentation
```

---

## 📊 Dataset Overview

*   **Source:** IBM HR Analytics Employee Attrition & Performance dataset (originally from Kaggle).
*   **Dimensions:** 1,470 employee records, 35 columns.
*   **Key Columns Analyzed:** `Age`, `Attrition` (Yes/No), `Department` (Sales, R&D, HR), `JobRole`, `MonthlyIncome`, `OverTime` (Yes/No), `YearsAtCompany`, `JobSatisfaction`, `EnvironmentSatisfaction`.

---

## 🚀 Quickstart & Setup Guide

### 1. Prerequisites
Ensure Python is installed. If Python is not on your PATH, replace `python` in the commands below with your system's python executable path (e.g. `& "C:\Users\prajw\AppData\Local\Programs\Python\Python312\python.exe"` on PowerShell).

### 2. Install Dependencies
Install all required libraries using pip:
```bash
python -m pip install pandas matplotlib seaborn streamlit plotly openpyxl
```

### 3. Step-by-Step Execution

#### Step A: Clean Raw Dataset
Run the data cleaning script. This filters out duplicates, drops invariant columns, bins ages, and outputs the cleaned CSV.
```bash
python Python/data_cleaning.py
```

#### Step B: Populate Local SQL Database & Run Analytics
Initialize the SQLite database, import the clean data, and output the SQL query results directly to the terminal:
```bash
python SQL/setup_sqlite_db.py
```

#### Step C: Generate Static EDA Visualizations
Create standard plots (salary distribution, age curves, and a correlation heatmap) and save them to the `Images/` folder:
```bash
python Python/eda.py
```

#### Step D: Run the Interactive Web Dashboard
Launch the Streamlit Business Intelligence (BI) application locally:
```bash
python -m streamlit run Dashboard/app.py
```
This will automatically open the dashboard in your default browser at `http://localhost:8501`.

---

## 📈 Key Business Insights

1.  **Overtime Overload:** Overtime is the leading driver of attrition. **30.5%** of employees working overtime leave the company, compared to only **10.4%** of non-overtime workers.
2.  **Sales Turn:** The **Sales department** has the highest turnover rate (**20.6%**), heavily driven by **Sales Representatives** who exhibit a **39.8%** attrition rate.
3.  **Early Career Vulnerability:** Employees aged **Under 25** show the highest attrition (**36.7%**), followed by those aged 25–34 (**19.7%**).
4.  **Compensation Buffer:** Realigning salaries for early tenure employees has a high retention impact; the median salary of those leaving ($3,200/mo) is far lower than those staying ($5,200/mo).
5.  **Satisfaction Correlation:** Low job satisfaction scales attrition up to **22.8%**, while high satisfaction drops it to **11.3%**.

---

## 🛠️ Tools Used
*   **Data Wrangling:** Python (Pandas, Numpy)
*   **Database Management:** SQL (SQLite / MySQL)
*   **Data Visualizations:** Seaborn, Matplotlib, Plotly Express
*   **Interactive BI Dashboard:** Streamlit
*   **Reporting:** Markdown
