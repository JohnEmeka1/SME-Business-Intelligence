# SME Business Intelligence & Sales Analytics

### Turning retail sales data into actionable business decisions using Python, MariaDB and Power BI.

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![MariaDB](https://img.shields.io/badge/MariaDB-003545?style=for-the-badge&logo=mariadb&logoColor=white)](https://mariadb.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white)](https://matplotlib.org/)
[![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)

---

## Project Overview

Small and medium-sized retail businesses often collect large amounts of sales data without having a structured way to understand their performance.

This project simulates a Nigerian electronics retail business and develops a business intelligence workflow for organizing, analyzing and presenting its operational data.

Using Python, MariaDB and Power BI, the project explores sales performance, product profitability, customer behaviour, store performance and marketing expenditure.

The goal is to turn raw transactional data into meaningful insights that can support better business decisions.

> **Project scope:** Data analytics and business intelligence. Machine learning and backend/API development are intentionally excluded from this version.

## Business Problem

The business needs answers to questions such as:

- Which products and categories generate the most revenue?
- Which categories produce the highest profit margins?
- Which stores perform best?
- Who are the most valuable customers?
- Which locations contribute most to revenue?
- What sales patterns exist across months and days of the week?
- How efficiently is the marketing budget being utilized?

Without proper data analysis, management may struggle to identify growth opportunities, improve profitability and allocate resources effectively.

## Project Objectives

- Generate and organize realistic synthetic retail datasets.
- Design a relational database for business transactions.
- Load structured data into MariaDB using Python.
- Perform exploratory and business-focused analysis with Pandas and NumPy.
- Visualize performance trends using Matplotlib.
- Present business performance through Power BI dashboard pages.
- Translate analytical findings into practical business recommendations.

## Key Features

- **Synthetic data generation:** Creates interconnected retail datasets representing customers, products, stores, orders, order items and marketing campaigns.
- **Database design:** Organizes business entities into relational MariaDB tables.
- **Data loading:** Uses Python to load CSV datasets into the database.
- **Sales analytics:** Calculates revenue, profit, units sold and average order value.
- **Product analytics:** Evaluates category performance, product contribution and profit margins.
- **Customer analytics:** Examines customer demographics, spending and location patterns.
- **Store analytics:** Compares revenue and profitability across business locations.
- **Marketing expenditure analysis:** Evaluates campaign budgets, spending and budget utilization.
- **Business intelligence:** Presents findings through Power BI dashboard screenshots and written recommendations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation, loading and analysis |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| MariaDB / MySQL | Relational data storage |
| Power BI | Business intelligence reporting |
| Git & GitHub | Version control and project documentation |

## Project Architecture

```text
Synthetic Retail Data (CSV)
          |
          v
Python Data Generation
          |
          v
Python Data Loading
          |
          v
MariaDB Relational Database
          |
          v
Python / Pandas Analysis
          |
          v
Business Insights & Visualizations
          |
          v
Power BI Dashboard
          |
          v
Business Recommendations
```

## Dataset Description

The project uses synthetic data designed to represent a Nigerian electronics retailer.

| Dataset | Description |
|---|---|
| customers.csv | Customer demographics and registration information |
| products.csv | Product names, categories, brands and prices |
| stores.csv | Store names and locations |
| orders.csv | Customer transactions, dates and payment methods |
| order_items.csv | Products, quantities, prices and discounts per order |
| marketing_campaigns.csv | Campaign channels, budgets and expenditure |

The generated datasets include:

- 500 customers
- 30 products
- 5 stores
- 15 marketing campaigns
- 2,000 orders
- Multiple order items per transaction

All datasets are synthetic and are not records of actual customers or business transactions.

## Database Design

The relational database contains six main tables:

```text
customers
    |
    | customer_id
    v
  orders -------- stores
    |
    | order_id
    v
order_items
    |
    | product_id
    v
 products

marketing_campaigns
```

The tables use primary and foreign keys to represent the relationships between customers, orders, stores, products and order items.

Marketing campaigns are analyzed separately in the current version because campaign-attributed sales have not been established.

## Analysis Performed

### 1. Sales Performance

- Total revenue
- Gross profit
- Profit margin
- Units sold
- Average order value
- Monthly sales trends

### 2. Product Performance

- Revenue by product and category
- Profit contribution
- Category profit margins
- Product sales volume

### 3. Customer Analysis

- Customer demographics
- Customer spending patterns
- Top customers by revenue
- Revenue by customer location
- Payment method distribution

### 4. Store Performance

- Revenue by store
- Store profitability
- Sales performance by day of the week
- Monthly and yearly revenue patterns

### 5. Marketing Campaign Analysis

- Total campaign budget
- Total campaign expenditure
- Budget utilization
- Remaining campaign budget
- Campaign spending by channel

**Analytical limitation:** Campaign revenue attribution is not available in the current dataset. Therefore, campaign ROI and ROAS are not claimed as measured results.

## Power BI Dashboard

The dashboard is organized into four analytical pages.

### Executive Overview

<!-- Replace the placeholder below with your screenshot -->
![Executive Overview](dashboard/dashboard_screenshots/executive_overview.png)

Provides a high-level view of revenue, profit, profit margin, units sold and average order value.

### Product Performance

<!-- Replace the placeholder below with your screenshot -->
![Product Performance](dashboard/dashboard_screenshots/product_performance.png)

Highlights product and category revenue, profitability, sales volume and margin performance.

### Customer & Geography

<!-- Replace the placeholder below with your screenshot -->
![Customer & Geography](dashboard/dashboard_screenshots/customer_geography.png)

Explores customer demographics, high-value customers, geographical performance and payment methods.

### Operations & Marketing

<!-- Replace the placeholder below with your screenshot -->
![Operations & Marketing](dashboard/dashboard_screenshots/operations_marketing.png)

Examines store performance, sales patterns and marketing budget utilization.

## Key Business Results

The analysis produced the following results for the period January 2024 to September 2026.

| Business Metric | Result |
|---|---:|
| Total Net Revenue | ₦2.09 Billion |
| Total Profit | ₦466 Million |
| Overall Profit Margin | 22.3% |
| Units Sold | 9,814 |
| Unique Customers | 488 |
| Average Order Value | ₦1.04 Million |

### Key Findings

1. **Computing leads revenue generation:** The category generated approximately ₦655 million, making it the strongest revenue contributor.
2. **Accessories lead in margin:** Accessories recorded a 34% profit margin, suggesting opportunities for product bundling.
3. **Mobile phones lead in sales volume:** The category sold approximately 1,398 units but recorded a lower margin of about 20%.
4. **Geographical concentration:** Wuse, Yaba and Victoria Island were among the strongest revenue-generating locations.
5. **Sunday sales performance:** Sunday generated the highest revenue among the days of the week.
6. **Marketing budget utilization:** Campaigns used 81.4% of their combined budget, leaving approximately ₦573,000 unspent.

## Business Recommendations

- Protect inventory availability for high-revenue categories such as Computing.
- Explore bundling accessories with laptops and smartphones to improve overall transaction value and margins.
- Review supplier costs and pricing strategies for lower-margin mobile phones.
- Prioritize inventory and location-based marketing in strong revenue-generating locations.
- Review staffing and promotional strategies around high-performing sales days.
- Connect marketing campaigns to attributable sales before making channel-level ROI decisions.

## Repository Structure

```text
SME-Business-Intelligence/
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   ├── stores.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── marketing_campaigns.csv
│
├── database/
│   └── schema.sql
│
├── src/
│   ├── generate_data.py
│   ├── load_data.py
│   ├── analyze_sales.py
│   ├── store_analysis.py
│   └── campaign_analysis.py
│
├── dashboard/
│   ├── README.md
│   └── dashboard_screenshots/
│       ├── executive_overview.png
│       ├── product_performance.png
│       ├── customer_geography.png
│       └── operations_marketing.png
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*The tree above describes the intended final structure. Adjust filenames to match the scripts actually included in the repository.*

## Local Setup & Installation

### Prerequisites

Install the following before running the project:

- Python 3.10 or later
- XAMPP with MariaDB
- Git
- Visual Studio Code

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/SME-Business-Intelligence.git
cd SME-Business-Intelligence
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local `.env` file using `.env.example` as a template.

Example:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=sme_database
```

Update the values to match your local MariaDB configuration. Never commit the actual `.env` file.

### 5. Create the database

Start MySQL/MariaDB from XAMPP.

Create the database:

```sql
CREATE DATABASE sme_database;
```

Import `database/schema.sql` into the database using phpMyAdmin or your preferred MariaDB client.

### 6. Generate the datasets

```bash
python src/generate_data.py
```

### 7. Load the data

```bash
python src/load_data.py
```

### 8. Run the analysis

```bash
python src/analyze_sales.py
python src/store_analysis.py
python src/campaign_analysis.py
```

### 9. View the dashboard

Open the dashboard screenshots in:

```text
dashboard/dashboard_screenshots/
```

The Power BI report images are included as static visual documentation. Interactive Power BI functionality requires the original report file, if separately provided.

## Challenges & What I Learned

### Relational Data Design

Working with customers, products, stores, orders and order items required an understanding of primary keys, foreign keys and table relationships.

### Data Integration

Combining information from multiple tables required careful merging and validation to ensure that sales and profit calculations were consistent.

### Business Metric Definition

Calculating revenue, gross profit, profit margin and average order value highlighted the importance of defining business metrics correctly before presenting them.

### Analytical Limitations

The marketing dataset contains campaign budgets and expenditure but does not currently link campaigns to attributable sales. Recognizing this limitation helped prevent unsupported ROI conclusions.

### Communicating Insights

The project reinforced that data analysis is not only about producing charts. It is about explaining what the findings mean and how they can support business decisions.

## Future Improvements

- Add campaign-level sales attribution to measure marketing ROI.
- Introduce automated data quality checks.
- Add interactive dashboard filtering and reporting.
- Explore forecasting and machine learning in a separate project.
- Develop automated reporting workflows.

## Author

**John Chukwuemeka**

Data Analytics | Business Intelligence | Python | SQL | Power BI

[GitHub](https://github.com/johnEmeka1) · [LinkedIn](https://www.linkedin.com/in/john-chukwuemeka-693420447/)

---

*This project uses synthetic data and is intended for educational, analytical and portfolio demonstration purposes.*