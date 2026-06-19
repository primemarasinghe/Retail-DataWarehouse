import pandas as pd
from sqlalchemy import create_engine


# SQL Server Connection


SERVER = "172.20.10.2"     
DATABASE = "SalesDW"
USERNAME = "sa"
PASSWORD = "primesh619@"

connection_string = (
    "mssql+pyodbc://sa:your_password@172.20.10.2:1433/SalesDW"
    "?driver=ODBC+Driver+18+for+SQL+Server"
    "&TrustServerCertificate=yes"
)

engine = create_engine(connection_string)


# Files to Load

tables = {
    "dim_customer": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/dim_customer.csv",
    "dim_product": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/dim_product.csv",
    "dim_location": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/dim_location.csv",
    "dim_shipping": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/dim_shipping.csv",
    "dim_market": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/dim_market.csv",
    "dim_date": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/dim_date.csv",
    "fact_sales": "/Users/primeshofficial/Documents/Retail-DataWarehouse/data/warehouse/fact_sales.csv"
}

# ----------------------------------
# Load Each Table
# ----------------------------------
for table_name, file_path in tables.items():
    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",   # change to "append" later if needed
        index=False
    )

    print(f"Loaded {table_name}")

print("All tables loaded successfully!")