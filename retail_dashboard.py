"""
Project 03: Retail Sales & Revenue Visual Dashboard
InternJourneys - Data Science Track

Run:
    python retail_dashboard.py

Default dataset:
    data/retail_sales.csv

Expected columns (case-insensitive):
    Order Date, Sales, Product Name, Region, Category

The script also recognizes common alternatives such as:
    InvoiceDate / Date, Revenue / Amount, Product, State / Country,
    Product Category.
"""

from pathlib import Path
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------- CONFIGURATION -----------------------------

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "retail_sales.csv"
OUTPUT_DIR = ROOT / "outputs" / "charts"

# Common dataset column-name alternatives.
COLUMN_ALIASES = {
    "order_date": ["order date", "order_date", "invoicedate", "invoice date", "date", "transaction date"],
    "sales": ["sales", "revenue", "amount", "total", "total sales", "line total"],
    "product": ["product name", "product", "description", "item", "item name"],
    "region": ["region", "state", "country", "market", "territory", "city"],
    "category": ["category", "product category", "product type", "department"],
}

sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams.update({
    "figure.figsize": (12, 6),
    "axes.titlesize": 17,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "savefig.dpi": 250,
})


def normalize_name(name):
    """Normalize a column name for matching."""
    return str(name).strip().lower().replace("-", " ").replace("_", " ")


def find_column(columns, aliases, required_name):
    """Find a matching input column, ignoring case and common naming differences."""
    normalized = {normalize_name(col): col for col in columns}
    for alias in aliases:
        key = normalize_name(alias)
        if key in normalized:
            return normalized[key]
    raise ValueError(
        f"Could not find a column for '{required_name}'. "
        f"Available columns: {list(columns)}. "
        f"Please rename the matching CSV column or update COLUMN_ALIASES."
    )


def load_and_clean_data(path):
    """Load the CSV, standardize required columns and clean essential fields."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}\n"
            "Place your retail CSV at data/retail_sales.csv."
        )

    raw = pd.read_csv(path)
    print(f"Original rows: {len(raw):,}")
    print(f"Original columns: {list(raw.columns)}")

    # Match the actual CSV column names to the names used by this project.
    selected = {
        standard: find_column(raw.columns, aliases, standard)
        for standard, aliases in COLUMN_ALIASES.items()
    }

    df = raw.rename(columns={
        selected["order_date"]: "Order Date",
        selected["sales"]: "Sales",
        selected["product"]: "Product Name",
        selected["region"]: "Region",
        selected["category"]: "Category",
    }).copy()

    # Convert dates and sales to usable formats.
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Sales"] = pd.to_numeric(
        df["Sales"].astype(str).str.replace(r"[$,]", "", regex=True),
        errors="coerce"
    )

    # Clean text columns.
    for col in ["Product Name", "Region", "Category"]:
        df[col] = df[col].astype("string").str.strip()

    before_duplicates = len(df)
    df = df.drop_duplicates()
    removed_duplicates = before_duplicates - len(df)

    before_invalid = len(df)
    df = df.dropna(subset=[
        "Order Date", "Sales", "Product Name", "Region", "Category"
    ])
    removed_invalid = before_invalid - len(df)

    # Negative values can represent returns/credits. Keep them out of the
    # revenue charts, but report how many were excluded.
    negative_rows = int((df["Sales"] < 0).sum())
    df = df[df["Sales"] >= 0].copy()

    if df.empty:
        raise ValueError("No valid non-negative sales records remain after cleaning.")

    print("\nDATA QUALITY SUMMARY")
    print(f"Rows after cleaning: {len(df):,}")
    print(f"Duplicate rows removed: {removed_duplicates:,}")
    print(f"Rows with missing/invalid essential fields removed: {removed_invalid:,}")
    print(f"Negative-sales rows excluded from revenue charts: {negative_rows:,}")

    return df


def save_chart(filename):
    """Save the current Matplotlib chart and close it."""
    path = OUTPUT_DIR / filename
    plt.tight_layout()
    plt.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close()
    print(f"Saved: {path.relative_to(ROOT)}")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = load_and_clean_data(DATA_PATH)

    # Add date features for time-based analysis.
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["Weekday"] = df["Order Date"].dt.day_name()

    total_revenue = df["Sales"].sum()
    record_count = len(df)
    average_sales_per_record = total_revenue / record_count if record_count else 0

    print("\nKEY METRICS")
    print(f"Total revenue: {total_revenue:,.2f}")
    print(f"Sales records: {record_count:,}")
    print(f"Average revenue per record: {average_sales_per_record:,.2f}")

    # 1. MONTHLY REVENUE TREND
    monthly = df.groupby("Month", as_index=False)["Sales"].sum()
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=monthly, x="Month", y="Sales", marker="o",
                 linewidth=2.8, color="#2878B5")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=35)
    plt.grid(alpha=0.25)
    save_chart("01_monthly_revenue.png")

    best_month = monthly.loc[monthly["Sales"].idxmax()]
    print("\nBUSINESS INSIGHT 1 — MONTHLY TREND")
    print(
        f"{best_month['Month'].strftime('%B %Y')} was the strongest month, "
        f"with revenue of {best_month['Sales']:,.2f}."
    )

    # 2. TOP 10 PRODUCTS BY REVENUE
    products = (
        df.groupby("Product Name")["Sales"].sum()
        .nlargest(10).sort_values().reset_index()
    )
    plt.figure(figsize=(12, 7))
    sns.barplot(data=products, x="Sales", y="Product Name",
                hue="Product Name", palette="viridis", legend=False)
    plt.title("Top 10 Products by Revenue")
    plt.xlabel("Revenue")
    plt.ylabel("Product")
    save_chart("02_top_products.png")

    best_product = products.iloc[-1]
    print("\nBUSINESS INSIGHT 2 — TOP PRODUCTS")
    print(
        f"{best_product['Product Name']} generated the highest revenue "
        f"among the top 10 products: {best_product['Sales']:,.2f}."
    )

    # 3. REGIONAL REVENUE SPLIT
    regions = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(9, 7))
    plt.pie(
        regions.values, labels=regions.index, autopct="%1.1f%%",
        startangle=140, colors=sns.color_palette("Set2", len(regions)),
        wedgeprops={"edgecolor": "white", "linewidth": 1.5}
    )
    plt.title("Regional Revenue Contribution")
    plt.axis("equal")
    save_chart("03_regional_revenue.png")

    leading_region = regions.idxmax()
    region_share = regions.max() / total_revenue * 100
    print("\nBUSINESS INSIGHT 3 — REGIONAL SPLIT")
    print(
        f"{leading_region} is the leading region, contributing "
        f"{region_share:.1f}% of total revenue."
    )

    # 4. WEEKDAY SALES PATTERN
    weekday_order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]
    weekdays = (
        df.groupby("Weekday")["Sales"].sum()
        .reindex(weekday_order).dropna().reset_index()
    )
    plt.figure(figsize=(12, 6))
    sns.barplot(data=weekdays, x="Weekday", y="Sales",
                hue="Weekday", palette="magma", legend=False)
    plt.title("Revenue by Day of the Week")
    plt.xlabel("Day")
    plt.ylabel("Revenue")
    plt.xticks(rotation=25)
    save_chart("04_weekday_sales.png")

    best_weekday = weekdays.loc[weekdays["Sales"].idxmax()]
    print("\nBUSINESS INSIGHT 4 — WEEKDAY PATTERN")
    print(
        f"{best_weekday['Weekday']} has the highest total revenue "
        f"({best_weekday['Sales']:,.2f})."
    )

    # 5. CATEGORY REVENUE SHARE
    categories = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    sns.barplot(
        x=categories.values, y=categories.index,
        hue=categories.index, palette="coolwarm", legend=False
    )
    plt.title("Revenue Contribution by Product Category")
    plt.xlabel("Revenue")
    plt.ylabel("Category")
    save_chart("05_category_share.png")

    leading_category = categories.idxmax()
    category_share = categories.max() / total_revenue * 100
    print("\nBUSINESS INSIGHT 5 — CATEGORY CONTRIBUTION")
    print(
        f"{leading_category} is the leading category, contributing "
        f"{category_share:.1f}% of total revenue."
    )

    # Save a compact cleaned dataset for reproducibility.
    cleaned_path = ROOT / "outputs" / "cleaned_retail_sales.csv"
    df.to_csv(cleaned_path, index=False)

    # Save actual business takeaways to a text file for README/report use.
    insights = [
        f"1. Monthly trend: {best_month['Month'].strftime('%B %Y')} was the strongest month, with revenue of {best_month['Sales']:,.2f}.",
        f"2. Top products: {best_product['Product Name']} generated the highest revenue among the top 10 products: {best_product['Sales']:,.2f}.",
        f"3. Regional split: {leading_region} led with {region_share:.1f}% of total revenue.",
        f"4. Weekday pattern: {best_weekday['Weekday']} had the highest total revenue ({best_weekday['Sales']:,.2f}).",
        f"5. Category contribution: {leading_category} led with {category_share:.1f}% of total revenue.",
    ]
    (ROOT / "outputs" / "business_insights.txt").write_text(
        "\n".join(insights) + "\n", encoding="utf-8"
    )

    print("\n" + "=" * 55)
    print("PROJECT COMPLETED SUCCESSFULLY")
    print(f"Five chart images are in: {OUTPUT_DIR}")
    print(f"Cleaned data saved to: {cleaned_path.relative_to(ROOT)}")
    print("Business insights saved to: outputs/business_insights.txt")
    print("=" * 55)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"\nERROR: {error}", file=sys.stderr)
        sys.exit(1)
