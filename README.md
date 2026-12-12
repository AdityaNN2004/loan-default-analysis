# Loan Default Data Quality Audit & Risk Analysis

## 📌 Project Overview
Analyzed 148,670 loan records to identify default drivers. The project uncovered a **99.45% target leakage** artifact, requiring a pivot from standard predictive modeling to a data quality audit and clean-data risk analysis. 

## 📊 Dashboard Preview

**Page 1: Data Quality Audit (The Leakage)**
![Page 1](Page1.png)

**Page 2: Business Risk Signals**
![Page 2](Page2.png)

## 🔍 Key Findings: The Data Leakage
*   **Primary Leak:** `rate_of_interest` is missing for 99.45% of defaults (36,439 records). Every single non-default has a rate populated. 
*   **Secondary Leak:** `dtir1` (Debt-to-Income) is also missing for 100% of the residual defaults.
*   **Conclusion:** The "24.64% default rate" is a data artifact. Zero defaults survive when both fields are populated.

## 📈 Business Risk Signals
Despite the leakage, underlying business signals were identified:
*   **DTI:** Borrowers with DTI > 50% default at 42.7% (vs 12% for medium DTI).
*   **Loan Type:** `type2` defaults at 34.5% (vs 22.8% for `type1`).
*   **Loan Limit:** Non-conforming (`ncf`) loans default at 33.2% (vs 24% for `cf`).

## 🛠️ Tools Used
*   **PostgreSQL:** Data extraction, validation, and aggregation.
*   **Python (Pandas, SQLAlchemy):** Data ingestion and cleaning.
*   **Power BI:** Two-tab dashboard for Data Quality Audit & Risk Segmentation.

## 📁 Files
*   `Loan_Default_Analysis.pbix` - Interactive Power BI Dashboard
*   `load_data.py` - Python script to load CSV to Postgres
*   `Page1.png`, `Page2.png` - Dashboard screenshots
