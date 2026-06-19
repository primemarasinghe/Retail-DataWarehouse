import logging
import os
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

INPUT_FILE = "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/raw/superstore.csv"
OUTPUT_FILE = "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/cleaned/superstore_cleaned.csv"

logger.info("Loading dataset...")

df = pd.read_csv(INPUT_FILE, encoding="latin1")
logger.info(f"Dataset loaded successfully.")
logger.info(f"Rows: {df.shape[0]}")
logger.info(f"Columns: {df.shape[1]}")

logger.info("Cleaning column names...")
df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(" ", "_")
      .str.replace("-", "_")

)


# Remove Duplicates

duplicate_rows = df.duplicated().sum()
logger.info(f"Duplicate rows found: {duplicate_rows}")
df.drop_duplicates(inplace=True)

# Handle Missing Values
logger.info("Handling missing values...")
numeric_columns = [
    "sales",
    "profit",
    "discount",
    "shipping_cost"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = df[col].fillna(0)
categorical_columns = [
    "segment",
    "market",
    "market2",
    "ship_mode",
    "order_priority"
]

for col in categorical_columns:
    if col in df.columns:
        df[col] = df[col].fillna("Unknown")


# Convert Date Columns
logger.info("Converting date columns...")

df["order.date"] = pd.to_datetime(df["order.date"])
df["ship.date"] = pd.to_datetime(df["ship.date"])

# Remove Unnecessary Columns
logger.info("Removing unnecessary columns...")
df.drop(
    columns=["row_id"],
    errors="ignore",
    inplace=True
)

# If record_count is constant (usually all 1s), remove it
if "record_count" in df.columns and df["record_count"].nunique() == 1:
    df.drop(columns=["record_count"], inplace=True)
    logger.info("Dropped 'record_count' column (constant value).")

# Remove Invalid Records
logger.info("Removing invalid records...")
df = df[df["sales"] > 0]
df = df[df["quantity"] > 0]
df = df[(df["discount"] >= 0) & (df["discount"] <= 1)]

# Feature Engineering
logger.info("Creating new columns...")
df["delivery_days"] = (
    df["ship.date"] - df["order.date"]
).dt.days
df["profit.margin"] = (
    df["profit"] / df["sales"]
).round(4)

# Prevent division by zero
df["profit.margin"] = df["profit.margin"].fillna(0)

# Final Validation

logger.info("Final data validation...")
logger.info(f"Final Rows: {df.shape[0]}")
logger.info(f"Final Columns: {df.shape[1]}")
logger.info("\nMissing Values:")
logger.info(df.isnull().sum())
logger.info("\nData Types:")
logger.info(df.dtypes)

# Save Cleaned Dataset
os.makedirs("data/cleaned", exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)
logger.info(f"Cleaned dataset saved to: {OUTPUT_FILE}")
logger.info("ETL Cleaning Completed Successfully!")