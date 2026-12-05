# 🛋️ IKEA Gifting — Customer Segmentation & RFM Analysis

**An end-to-end e-commerce customer analytics project using SQL, Python, and Power BI.**

Transforming raw retail transactions into actionable customer insights through data cleaning, RFM analysis, customer segmentation, and interactive business intelligence dashboards.

---

## 📌 Project Overview

Understanding customer behaviour is essential for improving customer retention, identifying high-value customers, and making better business decisions.

This project analyzes the **Online Retail II dataset**, containing approximately 1 million transaction records from December 2009 to December 2011, to understand purchasing patterns, customer value, and inactivity.

Using MySQL, Python, and Power BI, I developed an end-to-end analytical workflow that transforms raw transaction data into meaningful customer segments and interactive visualizations.

The project follows an IKEA-inspired gifting and retail theme, with a custom blue-and-yellow dashboard design.

### 🎯 Business Objectives

- Identify high-value customers based on purchasing behaviour.
- Understand customer purchasing frequency and spending patterns.
- Segment customers using the RFM (Recency, Frequency, Monetary) framework.
- Identify inactive and potentially churned customers.
- Analyze revenue contribution and customer value.
- Provide an interactive dashboard to support customer retention and business decisions.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| MySQL | Data cleaning, transformation, validation, and deduplication |
| Python (Pandas) | Data processing, RFM calculations, scoring, and segmentation |
| Power BI | Interactive dashboards, KPIs, and business analysis |
| DAX | Measures and calculated metrics |
| JSON | Custom Power BI dashboard theme |

---

## 📂 Dataset

**Dataset:** [Online Retail II — Kaggle](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store)

The project uses the Online Retail II transaction dataset, covering:

- **Time Period:** December 2009 – December 2011
- **Records:** Approximately 1 million transactions
- **Business Domain:** E-commerce / Online Retail

The dataset contains transaction-level information, including customer identifiers, invoice details, product descriptions, quantities, prices, and transaction dates.

---

## 🔄 Project Workflow

The project follows a three-stage analytical pipeline:

1. **SQL — Data Cleaning:** Prepare and validate raw transaction data.
2. **Python — Customer Analytics:** Calculate RFM metrics, assign scores, and segment customers.
3. **Power BI — Business Intelligence:** Visualize business performance, customer segments, and churn patterns.

---

## 🧹 1. Data Cleaning & Preparation — MySQL

The initial dataset required cleaning and standardization before analysis.

Using MySQL, I performed:

- Combined the two yearly datasets into a consolidated transaction table.
- Corrected and standardized data types.
- Identified and handled missing customer identifiers.
- Checked negative and invalid quantities.
- Identified and removed exact duplicate records.
- Prepared a cleaned dataset for downstream analysis.

**Output:** `retail_cleaned.csv`

**SQL Script:** `CLEANING.sql`

---

## 🐍 2. RFM Analysis & Customer Segmentation — Python

Using Python and Pandas, I transformed transaction-level data into customer-level metrics.

### RFM Methodology

RFM stands for:

| Metric | Definition | Business Interpretation |
|---|---|---|
| Recency (R) | Days since the customer's most recent purchase | How recently did the customer buy? |
| Frequency (F) | Number of distinct purchases | How often does the customer buy? |
| Monetary (M) | Total customer spending | How much does the customer spend? |

Each customer receives a score from **1 to 5** for each RFM metric.

The three scores are then used to classify customers into meaningful business segments.

### Customer Segments

| Segment | Definition | Business Interpretation |
|---|---|---|
| 🏆 Champions | R ≥ 4, F ≥ 4, M ≥ 4 | Recent, frequent, high-spending customers |
| 💙 Loyal | R ≥ 3, F ≥ 3 | Consistent repeat customers |
| ⚠️ At Risk | R ≤ 2, F ≥ 3 | Previously frequent customers who have not returned recently |
| 🆕 New | R ≥ 4, F ≤ 2 | Recently acquired customers with limited purchase history |
| 👀 Needs Attention | R = 3, F ≤ 2 | Customers showing moderate recency and low purchase frequency |
| 💤 Lost | All remaining customers | Customers with weaker RFM scores |

### Churn Identification

Customers who had not made a purchase in more than **90 days** were flagged as churned/inactive.

This threshold provides a simple way to identify customers who may require re-engagement.

> Note: The 90-day inactivity rule is a project-defined analytical assumption, not a confirmed business definition of churn.

### Python Processing

The Python workflow includes:

- Handling mixed transaction date formats.
- Converting transaction dates into standardized datetime values.
- Calculating customer-level Recency, Frequency, and Monetary values.
- Assigning RFM scores (1–5).
- Applying customer segmentation rules.
- Identifying inactive customers using the 90-day threshold.
- Exporting the final customer-level dataset for Power BI.

**Python Script:** `Python script/main.py`

**Output:** Final RFM customer dataset (CSV).

---

## 📊 3. Power BI Dashboard

The Power BI report contains three interactive pages, designed using a custom IKEA-inspired blue-and-yellow theme.

### Page 1 — Home

A landing page that provides navigation to the two main analytical sections.

- Business Overview
- RFM Analysis

### Page 2 — Business Overview

Provides a high-level view of overall business performance and customer activity.

**Key Performance Indicators:**

| KPI | Value |
|---|---:|
| Total Customers | 6K |
| Total Revenue | $17.37M |
| Churned Customers | 50.9% |
| Average Customer Value | $2.95K |

**Dashboard Features:**

- Six interactive dropdown filters.
- Revenue / Customer toggle button.
- Business performance overview.
- Interactive filtering and exploration.

### Page 3 — RFM Analysis

Focuses on customer segmentation, customer value, and inactivity patterns.

**Dashboard Features:**

- Customer segmentation breakdown.
- RFM analysis table.
- Segment / Country toggle.
- Customer distribution visualizations.
- Churn trend analysis.
- Monthly, quarterly, and yearly churn breakdowns.

---

## 📈 Key Business Questions Answered

The dashboard is designed to help answer the following questions:

1. How many customers are contributing to the business?
2. What is the overall revenue generated?
3. What is the average customer value?
4. What percentage of customers are inactive?
5. Which customer segments contribute the most value?
6. Which customers are at risk of being lost?
7. How are customers distributed across different countries?
8. How does customer inactivity change over time?
9. Where should customer retention and re-engagement efforts be focused?

---

## 💡 Key Project Takeaways

Through this project, I explored how transactional data can be converted into actionable customer intelligence.

The analysis provides a foundation for:

- Prioritizing high-value customers through Champions and Loyal segments.
- Identifying customers who may need re-engagement through At Risk and Needs Attention segments.
- Understanding the scale of customer inactivity.
- Comparing customer distribution across countries.
- Supporting data-driven customer retention strategies.

The dashboard connects customer-level RFM analysis with a broader business performance overview.

---

## 📁 Repository Structure

```text
IKEA-Gifting-RFM-Analysis/
│
├── CLEANING.sql
│
├── Python script/
│   └── main.py
│
├── IKEA DASHBOARD.pbix
│
├── IKEA Project Theme.json
│
├── IKEA Gifting BRD.docx
│
├── IKEA Gifting Dataset.zip
│
├── Images.zip
│
└── README.md
```

---

## ⚙️ How to Run the Project

### Prerequisites

Install or prepare the following:

- MySQL
- Python 3.x
- Pandas
- Power BI Desktop

### Step 1 — Download the Dataset

Download and extract the dataset from the repository or the original Kaggle source.

### Step 2 — Run SQL Cleaning

Open `CLEANING.sql` in MySQL.

Execute the queries to combine, clean, validate, and export the transaction data.

Expected output:

```text
retail_cleaned.csv
```

### Step 3 — Run the Python Script

Install the required dependency:

```bash
pip install pandas
```

Run:

```bash
python "Python script/main.py"
```

The script calculates RFM metrics, assigns customer scores, performs segmentation, identifies inactive customers, and exports the final customer-level CSV.

### Step 4 — Open the Power BI Dashboard

1. Open `IKEA DASHBOARD.pbix` using Power BI Desktop.
2. Navigate to **Transform Data → Data Source Settings**.
3. Update the CSV source path if required.
4. Apply changes and refresh the report.

The dashboard is now ready to explore.

---

## 📚 Business Requirements Document (BRD)

A Business Requirements Document was created before the analysis to define the project's business objectives, scope, analytical requirements, and expected deliverables.

**Document:** `IKEA Gifting BRD.docx`

This was included to demonstrate a business-first approach to analytics, connecting technical implementation with actual business requirements.

---

## 🧠 Challenges & Learnings

Building this project helped me understand the practical challenges of working across multiple data analytics tools.

Some of the key challenges I encountered:

- **Mixed Date Formats:** Handling inconsistent date formats in Pandas using `format='mixed'` and `dayfirst=True`.
- **Data Type Issues:** Resolving `Timedelta` versus integer comparison errors during inactivity calculations.
- **Power BI Data Types:** Ensuring numerical columns were correctly recognized before creating DAX measures.
- **Bookmark Management:** Configuring Power BI bookmarks to switch between visualizations without unintentionally resetting report filters.
- **End-to-End Integration:** Connecting SQL data preparation, Python-based customer analytics, and Power BI reporting into one workflow.

---

## 🚀 Future Improvements

Potential enhancements for the project include:

- Developing more targeted customer retention recommendations.
- Comparing customer segments by revenue contribution.
- Analyzing customer purchasing trends over time.
- Improving churn identification using historical purchasing behaviour.
- Automating the data preparation and refresh pipeline.
- Adding customer cohort and retention analysis.

---

## 👨‍💻 Author

**Data Analytics Portfolio Project**

Built using MySQL, Python, and Power BI.

If you have suggestions, feedback, or ideas for improving the analysis, feel free to open an issue or contribute to the project.

⭐ If you find this project useful, consider giving the repository a star!
