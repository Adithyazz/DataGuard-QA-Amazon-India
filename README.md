# DataGuard QA – Amazon India

### End-to-End Data Quality Assurance & Testing Project

An end-to-end Data Quality Assurance project built using **Python, Pytest, MySQL, SQL, Microsoft Excel, and Power BI** to validate, test, reconcile, and analyze Amazon India sales data.

The project demonstrates a practical QA workflow involving requirement analysis, test scenario design, automated data validation, SQL testing, defect documentation, Excel-based quality reporting, data warehouse reconciliation, and interactive Power BI dashboards.

---

## Project Overview

DataGuard QA simulates a real-world Data Quality Assurance project in which sales data is validated before being used for business reporting and analytics.

The project processes the Amazon Sale Report dataset, identifies data quality issues, performs automated and SQL-based checks, validates warehouse metrics, and presents business insights through Power BI.

### Key Objectives

- Understand requirements and translate them into test scenarios and test cases.
- Validate data completeness, uniqueness, validity, and consistency.
- Identify missing values, duplicate records, and invalid data.
- Perform database validation using SQL queries.
- Automate data quality checks using Python and Pytest.
- Reconcile data between staging tables, warehouse tables, and reporting views.
- Document defects and prepare structured QA reports.
- Build interactive dashboards to communicate business and data quality insights.

---

## Project Architecture

```text
       Amazon Sale Report Dataset
                   |
                   v
          Python + Pandas
         Data Validation / ETL
                   |
                   v
             MySQL Database
                   |
          ---------------------
          |                   |
          v                   v
   Staging Tables       Data Warehouse
          |             Fact & Dimensions
          |                   |
          v                   v
    SQL Quality Checks & KPI Reconciliation
                   |
          ---------------------
          |                   |
          v                   v
     Excel QA Report      Power BI Dashboard
          |
          v
   Test Cases & Defect Log
```

---

## Dataset Information

**Dataset:** Amazon Sale Report

**Source:** Public Kaggle dataset.

The original dataset contains:

| Attribute | Value |
|---|---:|
| Total records | 128,976 |
| Source columns | 21 |
| Distinct orders | 120,229 |
| Date range | 31 March 2022 – 29 June 2022 |
| Total quantity | 116,646 |
| Total revenue | ₹78,590,170.25 |

The original CSV dataset is not included in this GitHub repository. Download the dataset separately and place it in the `data/raw/` directory.

**Important:** This project uses a public dataset for educational and portfolio purposes. It is not connected to Amazon's live systems, APIs, or production databases.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and validation |
| Pandas | Data cleaning and analysis |
| Pytest | Automated testing |
| MySQL 8 | Database and data warehouse |
| SQL | Data validation and reconciliation |
| SQLAlchemy | Python–MySQL connectivity |
| PyMySQL | MySQL database driver |
| Microsoft Excel | QA reporting and test documentation |
| Power BI | Interactive dashboards and visualization |
| Git & GitHub | Version control and project hosting |

---

## Project Features

### 1. Requirement Analysis and Test Documentation

Created structured QA documentation to convert project requirements into testable scenarios.

Includes:
- Requirement documentation.
- Test scenarios.
- Test cases.
- Expected results.
- Quality validation criteria.
- Defect documentation.

### 2. Python Data Quality Testing

Implemented automated data quality checks using Python and Pandas.

Validations include:
- Missing required values.
- Duplicate records.
- Missing monetary amounts.
- Invalid quantities.
- Data type and value validation.
- Data consistency checks.

### 3. Automated Testing with Pytest

Used Pytest to execute automated validation tests and verify project functionality.

**Latest recorded result:**
- 14 tests passed.
- 0 tests failed.
- 0 tests skipped.

### 4. SQL Database Testing

Used MySQL queries to validate staging data, warehouse records, and reporting views.

SQL validation includes:
- Record count validation.
- Duplicate source index checks.
- Missing value checks.
- Aggregation and grouping checks.
- Data integrity validation.
- Revenue and quantity reconciliation.

**Latest recorded result:** 16 out of 16 SQL quality checks passed.

Known source-data issues are classified as informational findings where appropriate rather than incorrectly treating every source issue as a failed test.

### 5. Data Warehouse Validation

Designed a warehouse structure containing:

- Staging tables.
- Fact table: `fact_amazon_sales`.
- Date dimension: `dim_date`.
- Product dimension: `dim_product`.
- Location dimension: `dim_location`.

Validated warehouse records against source and reporting data.

### 6. KPI Reconciliation

Compared key business metrics across source staging data, warehouse records, and Power BI reporting views.

| KPI | Validated Result |
|---|---:|
| Total Orders | 120,229 |
| Units Sold | 116,646 |
| Total Revenue | ₹78,590,170.25 |
| Revenue Difference | ₹0.00 |

**Latest recorded result:** All 6 KPI reconciliation checks passed.

### 7. Excel-Based QA Reporting

Generated an Excel QA workbook:

`DataGuard_QA_Quality_Report.xlsx`

The workbook contains seven sheets:

1. Summary
2. Requirements
3. Test Scenarios
4. Test Cases
5. Quality Results
6. Data Quality Guide / Dimensions
7. Defect Log

The workbook provides structured documentation of test coverage, validation outcomes, and identified data issues.

Manual test cases are maintained separately from automated test results and should be marked as executed only after actual execution.

### 8. Defect Identification and Documentation

Created sample defective datasets to test whether validation rules identify common data issues.

The defect scenarios include:
- Missing Order ID.
- Invalid date.
- Negative quantity.
- Fractional quantity.
- Negative amount.
- Nonnumeric amount.
- Unexpected currency.
- Unexpected country.
- Blank order status.
- Missing required column.

**Latest recorded result:** All 10 seeded defect scenarios were detected.

A Jira-compatible CSV file was also prepared for defect import. The defects have not been imported into a live Jira project.

### 9. Power BI Dashboard

Developed a two-page interactive dashboard using Power BI.

**Page 1 – Sales Overview**

- Total Revenue.
- Total Orders.
- Units Sold.
- Average Order Value.
- Monthly Revenue Trend.
- Top Categories by Revenue.
- Revenue by State.
- Order Status Distribution.
- State, Date, Category, and Fulfilment slicers.

**Page 2 – Operations & Data Quality**

- Total Sales Records.
- Distinct Cancelled Orders.
- Total Revenue.
- Missing Amount Records.
- Order Status Distribution.
- Orders by Fulfilment.

The dashboard helps users explore sales performance and understand operational and data quality indicators.

---

## Data Quality Findings

The project identified the following notable findings in the original dataset:

| Data Quality Finding | Records |
|---|---:|
| Missing Amount | 7,800 |
| Exact duplicate rows | 168 |
| Missing Fulfilled By | 89,713 |
| Missing shipping location fields | 35 |

These findings are reported rather than silently removed or replaced with fabricated values.

For example, missing Amount values are not automatically replaced with zero, and duplicate source records are retained for investigation.

---

## Project Structure

```text
DataGuard-QA-Amazon-India/
│
├── data/
│   └── raw/
│       └── (Place the downloaded CSV here)
│
├── docs/
│   └── (Project documentation)
│
├── jira/
│   └── (Defect tracking resources)
│
├── powerbi/
│   ├── DataGuard_Amazon_India_Sales_Dashboard.pbix
│   ├── amazon_sales_dax_measures.dax
│   └── (Dashboard guides and resources)
│
├── reports/
│   └── README.md
│
├── sql/
│   └── (MySQL scripts and analytics queries)
│
├── src/
│   ├── quality_checks.py
│   ├── sql_quality_checks.py
│   ├── validate_kpis.py
│   ├── export_quality_excel.py
│   └── (Other Python modules)
│
├── tests/
│   └── (Pytest test modules)
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pytest.ini
├── run_checks.py
├── START_HERE.bat
└── README.md
```

Generated reports and the original dataset are maintained locally and are not necessarily included in the public repository.

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.11 or later.
- MySQL Server 8.
- MySQL Workbench.
- Microsoft Excel.
- Power BI Desktop.
- Git.

### Step 1 – Clone the Repository

```bash
git clone https://github.com/Adithyazz/DataGuard-QA-Amazon-India.git
```

Navigate into the project:

```bash
cd DataGuard-QA-Amazon-India
```

### Step 2 – Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 3 – Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4 – Configure Database Credentials

Create a local `.env` file using `.env.example` as a template.

Example:

```env
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_DATABASE=dataguard
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
```

Replace the placeholder with your local MySQL password.

**Security:** Never commit your `.env` file, database passwords, API keys, or other credentials to GitHub.

### Step 5 – Add the Dataset

Download the Amazon Sale Report dataset separately.

Place the CSV file at:

```text
data/raw/Amazon Sale Report.csv
```

### Step 6 – Database Setup

Create or configure the `dataguard` database using the provided SQL setup scripts.

Load the dataset using the Python data-loading module:

```bash
python -m src.load_data
```

For an existing database, review the SQL scripts before executing any warehouse rebuild or replacement operations. Do not rerun destructive warehouse scripts against an existing database without understanding their effects.

### Step 7 – Execute Quality Checks

Run Python data quality checks:

```bash
python -m src.quality_checks
```

Run SQL quality checks:

```bash
python -m src.sql_quality_checks
```

Run automated tests:

```bash
python -m pytest -v
```

Run KPI reconciliation:

```bash
python -m src.validate_kpis
```

Generate the Excel QA workbook:

```bash
python -m src.export_quality_excel
```

---

## Important Project Results

| Validation Area | Recorded Result |
|---|---|
| Pytest automation | 14 passed |
| SQL quality checks | 16 passed |
| KPI reconciliation | 6 passed |
| Seeded defect detection | 10 detected |
| Excel QA workbook | Generated |
| Power BI dashboard | 2 pages developed |

These are the recorded results from the completed project workflow. Results may vary when users run the project with a different dataset or database configuration.

---

## Project Limitations

- The project uses a static public dataset rather than a live Amazon data source.
- The source data contains missing values and duplicate records.
- Product analysis is based on the available category and size fields.
- The dataset does not provide a complete customer and product relational model.
- API testing, Playwright, Selenium, and live Jira integration are outside the implemented project scope.
- Manual test cases must be executed separately before being marked as passed.

---

## Skills Demonstrated

- Software Testing Fundamentals.
- Requirement Analysis.
- Test Scenario and Test Case Design.
- Data Quality Assurance.
- Python Scripting.
- Automated Testing with Pytest.
- SQL Querying and Database Validation.
- Data Warehouse Reconciliation.
- Microsoft Excel Reporting.
- Power BI Dashboard Development.
- Defect Identification and Documentation.
- Git and GitHub Version Control.
- Analytical Thinking and Problem Solving.

---

## Future Enhancements

- Add web application testing using Playwright or Selenium.
- Introduce API testing using Postman.
- Integrate Jira or Azure DevOps for defect management.
- Add CI/CD automation for test execution.
- Expand data validation to additional datasets.
- Explore cloud-based ETL and data quality monitoring.

---

## Author

**Adithya Jamudugani**

GitHub: [Adithyazz](https://github.com/Adithyazz)

Project Repository: [DataGuard-QA-Amazon-India](https://github.com/Adithyazz/DataGuard-QA-Amazon-India)

---

*DataGuard QA – Amazon India | Data Quality Assurance & Testing Portfolio Project*