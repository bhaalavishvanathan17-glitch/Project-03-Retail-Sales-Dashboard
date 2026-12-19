# Project 03: Retail Sales & Revenue Visual Dashboard

A beginner-friendly retail analytics project built with Python, Pandas, Matplotlib and Seaborn for the InternJourneys Data Science track.

## What this project does

- Loads and cleans a retail sales CSV.
- Removes duplicate rows and records missing essential fields.
- Converts order dates and sales values into usable formats.
- Creates five business charts.
- Prints five data-driven business insights.
- Exports a cleaned CSV and an insights text file.

## Five charts

1. Monthly revenue trend
2. Top 10 products by revenue
3. Regional revenue contribution
4. Revenue by weekday
5. Revenue contribution by product category

## Folder structure

```text
Project-03-Retail-Sales-Dashboard/
├── data/
│   └── README.md
├── outputs/
│   └── charts/
├── retail_dashboard.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 1. Get a dataset

Download a retail sales CSV, for example the [Sample Superstore dataset on Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final).

Place the CSV at `data/retail_sales.csv`.

Required information: order date, sales/revenue, product name, region and category. The script supports common alternative column names. If your dataset uses unusual names, update `COLUMN_ALIASES` near the top of `retail_dashboard.py`.

**Dataset note:** Use a dataset you are permitted to share publicly. Do not commit private customer information.

## 2. Set up on macOS

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 3. Run the analysis

```bash
python retail_dashboard.py
```

The script creates:

```text
outputs/
├── cleaned_retail_sales.csv
├── business_insights.txt
└── charts/
    ├── 01_monthly_revenue.png
    ├── 02_top_products.png
    ├── 03_regional_revenue.png
    ├── 04_weekday_sales.png
    └── 05_category_share.png
```

## 4. Add chart screenshots to this README

After running the script, add the following Markdown image sections. GitHub will display the saved chart images directly in this README.

### 1. Monthly Revenue Trend

![Monthly Revenue Trend](outputs/charts/01_monthly_revenue.png)

**Business takeaway:** Read the chart and identify the strongest and weakest months. Use the actual figures from `outputs/business_insights.txt`.

### 2. Top 10 Products

![Top 10 Products](outputs/charts/02_top_products.png)

**Business takeaway:** Identify which products generate the most revenue. High revenue does not necessarily mean high profit.

### 3. Regional Revenue Split

![Regional Revenue](outputs/charts/03_regional_revenue.png)

**Business takeaway:** Compare regional contributions and identify the strongest market.

### 4. Weekday Sales Pattern

![Weekday Sales](outputs/charts/04_weekday_sales.png)

**Business takeaway:** Identify the weekday with the highest total revenue. Consider staffing and promotions, while remembering that totals can be affected by the number of dates in the dataset.

### 5. Category Revenue Share

![Category Revenue](outputs/charts/05_category_share.png)

**Business takeaway:** Identify the category contributing the largest share of revenue. Revenue is not the same as profit.

## 5. Push to GitHub

```bash
git init
git add .
git commit -m "Complete Project 03 Retail Sales Dashboard"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Project-03-Retail-Sales-Dashboard.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Important analysis notes

- The script treats each CSV row as a sales record. The printed average is average revenue per row, not necessarily average order value.
- Negative sales rows may represent returns or credits. They are excluded from the five positive-revenue charts and counted in the cleaning summary.
- The weekday chart compares total revenue by weekday, not average revenue per occurrence of each weekday.
- These charts analyze revenue, not profit, because cost data is not required by this project.
- Use the generated figures and insights from your own dataset. Do not copy example numbers from tutorials.

## Skills demonstrated

Python, Pandas, data cleaning, feature engineering, exploratory data analysis, data visualization, business interpretation, Git and GitHub.
