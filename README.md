# Motorcycle Part Sales Analysis

An end-to-end data analysis project covering synthetic data generation, data cleaning, exploratory data analysis (EDA), and an interactive Power BI dashboard for motorcycle spare-part sales.

## 📁 Project Structure

```
.
├── dataset.py               # Generates a synthetic raw sales dataset
├── clean.py                 # Cleans and transforms the raw dataset
├── eda.py                   # Performs exploratory data analysis with visualizations
├── dashboard.pbix           # Power BI dashboard built on the cleaned data
├── screenshots/
│   └── dashboard.png        # Screenshot of the Power BI dashboard
└── README.md
```

## 📊 Project Overview

This project simulates a motorcycle spare-parts sales operation across multiple warehouses and cities in India, then processes that data into a clean, analysis-ready format for reporting and visualization.

The pipeline has three stages:

1. **Data Generation** (`dataset.py`) – creates a synthetic dataset of 10,000 sales transactions.
2. **Data Cleaning** (`clean.py`) – handles missing values, removes duplicates, standardizes formatting, and engineers new features.
3. **Exploratory Data Analysis** (`eda.py`) – generates summary statistics and visual insights.
4. **Dashboard** (`dashboard.pbix`) – an interactive Power BI report built from the cleaned dataset.

## 📷 Dashboard Preview

![Power BI Dashboard](https://github.com/vishnuvardhan939/Motorcycle_Parts_Sales_Analysis/blob/9b2021665be1c5220938c9172f53e6cd39e70491/Screenshot%202026-08-25%20205646.png)

*Interactive Power BI dashboard showing revenue trends, category performance, and warehouse-wise breakdowns.*

## 🧾 Dataset Description

Each record represents a single sales transaction with the following fields:

| Column | Description |
|---|---|
| `Sale_ID` | Unique identifier for the transaction |
| `Date` | Date of sale |
| `Warehouse_ID` | Warehouse fulfilling the order (WH1, WH2, WH3) |
| `Product_Category` | Category of the part (Engine Parts, Brake Systems, Tires, Accessories) |
| `Product_Name` | Specific product sold |
| `Quantity` | Units sold |
| `Unit_Price` | Price per unit |
| `Discount` | Discount applied to the order |
| `Returns` | Units returned |
| `Location` | City where the sale occurred |

After cleaning, an additional derived column is added:

| Column | Description |
|---|---|
| `netrevenue` | `(Quantity × Unit_Price) − Discount − (Returns × Unit_Price)` |
| `month_year` | Sale date truncated to month for trend analysis |

## ⚙️ Setup

### Requirements
```
pandas
matplotlib
seaborn
```

Install dependencies:
```bash
pip install pandas matplotlib seaborn
```

### Usage

**1. Generate the raw dataset**
```bash
python dataset.py
```
Produces `motorcycle_part_sales_10000.csv`.

**2. Clean the dataset**

Update the file path inside `clean.py` to point to your raw CSV, then run:
```bash
python clean.py
```
Produces `motorcycle_part_sales_cleaned.csv`.

**3. Run exploratory data analysis**

Update the file path inside `eda.py` to point to your cleaned CSV, then run:
```bash
python eda.py
```
This generates:
- Distribution of net revenue
- Monthly net revenue trend
- Top product categories by revenue
- Warehouse-wise revenue performance

**4. Explore the dashboard**

Open `dashboard.pbix` in [Power BI Desktop](https://www.microsoft.com/power-bi/) to explore the interactive report. A static preview is included above and in `screenshots/dashboard.png`.

> **Note:** File paths in `clean.py` and `eda.py` are currently hardcoded (Windows-style paths). Update these to match your local environment before running.

## 📈 Key Analyses

- **Revenue distribution** – how net revenue is spread across transactions
- **Monthly trends** – seasonality and growth patterns over time
- **Category performance** – which part categories drive the most revenue
- **Warehouse performance** – comparative revenue across warehouses

## 🛠️ Tech Stack

- **Python** – data generation, cleaning, and EDA (`pandas`, `matplotlib`, `seaborn`)
- **Power BI** – interactive dashboard and reporting

## 📌 Notes

- The dataset used here (`dataset.py`) is **synthetically generated** for demonstration/practice purposes and does not reflect real sales data.
- Missing values in key numeric fields are filled with `0`, and missing categorical fields are filled with `"Unknown"` during cleaning.
