# 🏍️ Motorcycle Parts Sales Analysis | Python & Power BI

An end-to-end analytics project on motorcycle spare-part sales: a Python pipeline that generates data, cleans it and runs exploratory analysis, followed by an interactive Power BI dashboard.

![Power BI Dashboard](https://github.com/vishnuvardhan939/Motorcycle_Parts_Sales_Analysis/blob/601c88dae5caf9695ad6be5118d96cff1454a59d/images/Screenshot%202026-08-25%20220116.png)
*Power BI dashboard showing revenue trends, category performance and warehouse-wise breakdowns.*

---

## 📌 Business Problem

A spare-parts business operating through several warehouses and cities needs to know **which product categories earn the most, which warehouses perform best, and how revenue changes month to month**, so it can plan stock and focus on its strongest products and locations.

---

## 🔍 Key Findings

> Replace every `[X]` with the real value from your dashboard or EDA output.

- **Total net revenue:** [X] across 10,000 transactions.
- **Top category:** [Category name] generated [X]% of net revenue.
- **Top warehouse:** [WH name] led with [X] in net revenue, compared with [X] for the lowest warehouse.
- **Monthly trend:** Net revenue peaked in [Month Year] and was lowest in [Month Year].
- **Returns impact:** Returns reduced revenue by about [X]%.
- **Top city:** [City] had the highest sales.

*The dataset is synthetic (see Notes), so these results show what the pipeline and dashboard can produce, not real business performance.*

---

## 💡 Business Recommendations

- **Stock planning:** Keep more inventory of [top category] since it drives the most revenue.
- **Warehouse review:** Investigate why [lowest warehouse] trails the others and compare its product mix with the leader.
- **Seasonal planning:** Prepare for demand around the peak month, [Month].
- **Returns:** Look at which products have high return rates and whether quality or fit is the cause.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data generation, cleaning and analysis |
| Pandas | Data cleaning and transformation |
| Matplotlib, Seaborn | Visualizations in the EDA step |
| Power BI | Interactive dashboard and reporting |

---

## 🔄 Project Pipeline

1. **Data generation** (`scripts/dataset.py`): creates a synthetic dataset of 10,000 sales transactions.
2. **Data cleaning** (`scripts/clean.py`): handles missing values, removes duplicates, standardizes formats and creates new columns.
3. **Exploratory data analysis** (`scripts/eda.py`): produces summary statistics and charts.
4. **Dashboard** (`dashboard/dashboard.pbix`): Power BI report built on the cleaned data.

### Data cleaning steps

- Filled missing numeric values with `0` and missing categories with `Unknown`.
- Removed duplicate rows (found: [X]).
- Standardized text and date formats.
- Created `netrevenue` and `month_year` columns.

---

## 🧾 Dataset

Each row is one sales transaction.

| Column | Description |
|---|---|
| `Sale_ID` | Unique transaction ID |
| `Date` | Date of sale |
| `Warehouse_ID` | Warehouse fulfilling the order (WH1, WH2, WH3) |
| `Product_Category` | Engine Parts, Brake Systems, Tires or Accessories |
| `Product_Name` | Specific product sold |
| `Quantity` | Units sold |
| `Unit_Price` | Price per unit |
| `Discount` | Discount applied to the order |
| `Returns` | Units returned |
| `Location` | City where the sale occurred |

**Columns created during cleaning:**

| Column | Description |
|---|---|
| `netrevenue` | `(Quantity × Unit_Price) − Discount − (Returns × Unit_Price)` |
| `month_year` | Sale date reduced to month, for trend analysis |

---

## 📈 Analyses Performed

- **Revenue distribution:** how net revenue is spread across transactions.
- **Monthly trend:** seasonality and growth over time.
- **Category performance:** which part categories bring in the most revenue.
- **Warehouse performance:** revenue compared across warehouses.

---

## 📁 Repository Structure

```text
Motorcycle_Parts_Sales_Analysis/
├── scripts/
│   ├── dataset.py        # generates the synthetic raw dataset
│   ├── clean.py          # cleans and transforms the data
│   └── eda.py            # exploratory analysis and charts
├── dashboard/
│   └── dashboard.pbix    # Power BI dashboard
├── images/
│   └── dashboard-preview.png
└── README.md
```

If you keep the generated CSV files in the repository, put them in a `data/` folder.

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/vishnuvardhan939/Motorcycle_Parts_Sales_Analysis.git
   cd Motorcycle_Parts_Sales_Analysis
   ```
2. Install the libraries:
   ```bash
   pip install pandas matplotlib seaborn
   ```
3. Generate the raw data:
   ```bash
   python scripts/dataset.py
   ```
   This creates `motorcycle_part_sales_10000.csv`.
4. Clean the data. Update the file path inside `scripts/clean.py` so it points to your CSV, then run:
   ```bash
   python scripts/clean.py
   ```
   This creates `motorcycle_part_sales_cleaned.csv`.
5. Run the analysis. Update the path inside `scripts/eda.py` to the cleaned CSV, then run:
   ```bash
   python scripts/eda.py
   ```
6. Open `dashboard/dashboard.pbix` in [Power BI Desktop](https://www.microsoft.com/power-bi/) to explore the dashboard.

**Note:** File paths in `clean.py` and `eda.py` may be set for a Windows computer. Change them to match your own folders before running.

---

## ⚠️ Limitations

- The data is **synthetic**, so findings reflect how it was generated and not real sales.
- Filling missing numeric values with `0` can understate revenue. Using the median or removing those rows could give different totals.
- Only three warehouses and four product categories are included.
- The analysis describes the past and doesn't forecast future sales.

---

## 🔮 Future Improvements

- Replace hardcoded file paths with relative paths so scripts run without edits.
- Add profit margin analysis if cost data is available.
- Add return-rate analysis by product.
- Add a forecast of monthly revenue.
- Repeat the analysis on a real sales dataset.

---

## 📌 Notes

- The dataset comes from `dataset.py` and is generated for practice and demonstration only.
- Missing numeric values are filled with `0` and missing categories with `Unknown` during cleaning.

---

## 👨‍💻 Author

**Vishnu Vardhan Thumpera**
Aspiring Data Analyst | Python | Pandas | SQL | Power BI | Advanced Excel

- GitHub: [vishnuvardhan939](https://github.com/vishnuvardhan939)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/vishnu-vardhan-426241433/)
