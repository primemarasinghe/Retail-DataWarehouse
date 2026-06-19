import pandas as pd
import os

# -----------------------------
# Load cleaned data
# -----------------------------
df = pd.read_csv("/Users/primeshofficial/Documents/Retail-DataWarehouse/data/cleaned/superstore_cleaned.csv")

# Create output folder
output_dir = "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse"
os.makedirs(output_dir, exist_ok=True)

# -----------------------------
# Customer Dimension
# -----------------------------
dim_customer = (
    df[["customer.id", "customer.name", "segment"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_customer.insert(0, "customer_key", range(1, len(dim_customer) + 1))

# -----------------------------
# Product Dimension
# -----------------------------
dim_product = (
    df[["product.id", "product.name", "category", "sub.category"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_product.insert(0, "product_key", range(1, len(dim_product) + 1))

# -----------------------------
# Location Dimension
# -----------------------------
dim_location = (
    df[["city", "state", "region", "country"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_location.insert(0, "location_key", range(1, len(dim_location) + 1))

# -----------------------------
# Shipping Dimension
# -----------------------------
dim_shipping = (
    df[["ship.mode", "order.priority"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_shipping.insert(0, "shipping_key", range(1, len(dim_shipping) + 1))

# -----------------------------
# Market Dimension
# -----------------------------
dim_market = (
    df[["market", "market2"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_market.insert(0, "market_key", range(1, len(dim_market) + 1))

# -----------------------------
# Date Dimension
# -----------------------------
dates = pd.concat([
    df["order.date"],
    df["ship.date"]
]).drop_duplicates().reset_index(drop=True)

dim_date = pd.DataFrame({
    "date": pd.to_datetime(dates)
})

dim_date["date_key"] = dim_date["date"].dt.strftime("%Y%m%d").astype(int)
dim_date["day"] = dim_date["date"].dt.day
dim_date["month"] = dim_date["date"].dt.month
dim_date["month_name"] = dim_date["date"].dt.month_name()
dim_date["quarter"] = dim_date["date"].dt.quarter
dim_date["year"] = dim_date["date"].dt.year
dim_date["week"] = dim_date["date"].dt.isocalendar().week
dim_date["day_name"] = dim_date["date"].dt.day_name()

dim_date = dim_date[
    [
        "date_key",
        "date",
        "day",
        "month",
        "month_name",
        "quarter",
        "year",
        "week",
        "day_name",
    ]
]

# -----------------------------
# Build lookup keys
# -----------------------------
fact = df.copy()

fact = fact.merge(
    dim_customer[["customer.id", "customer_key"]],
    on="customer.id",
    how="left"
)

fact = fact.merge(
    dim_product[["product.id", "product_key"]],
    on="product.id",
    how="left"
)

fact = fact.merge(
    dim_location,
    on=["city", "state", "region", "country"],
    how="left"
)

fact = fact.merge(
    dim_shipping,
    on=["ship.mode", "order.priority"],
    how="left"
)

fact = fact.merge(
    dim_market,
    on=["market", "market2"],
    how="left"
)

fact["order_date_key"] = (
    pd.to_datetime(fact["order.date"])
    .dt.strftime("%Y%m%d")
    .astype(int)
)

fact["ship_date_key"] = (
    pd.to_datetime(fact["ship.date"])
    .dt.strftime("%Y%m%d")
    .astype(int)
)

# -----------------------------
# Fact Table
# -----------------------------
fact_sales = fact[
    [
        "order.id",
        "customer_key",
        "product_key",
        "location_key",
        "shipping_key",
        "market_key",
        "order_date_key",
        "ship_date_key",
        "quantity",
        "sales",
        "profit",
        "discount",
        "shipping.cost",
        "delivery_days",
        "profit.margin",
    ]
].copy()

fact_sales.insert(0, "sales_key", range(1, len(fact_sales) + 1))

# -----------------------------
# Save CSVs
# -----------------------------
dim_customer.to_csv(f"{output_dir}/dim_customer.csv", index=False)
dim_product.to_csv(f"{output_dir}/dim_product.csv", index=False)
dim_location.to_csv(f"{output_dir}/dim_location.csv", index=False)
dim_shipping.to_csv(f"{output_dir}/dim_shipping.csv", index=False)
dim_market.to_csv(f"{output_dir}/dim_market.csv", index=False)
dim_date.to_csv(f"{output_dir}/dim_date.csv", index=False)
fact_sales.to_csv(f"{output_dir}/fact_sales.csv", index=False)

print("Data warehouse tables created successfully!")