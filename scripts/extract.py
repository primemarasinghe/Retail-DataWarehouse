import pandas as pd

def extract_data(file_path):
    df = pd.read_csv(file_path , encoding="latin1")
    print("Data extracted successfully")
    print(df.head(10))
    print("Data info")
    print(df.info())
    print("Data description")
    print(df.describe())
    print("Null values")
    print(df.isnull().sum())
    print("Duplicate values")
    print(df.duplicated().sum())
    print("Columns")
    print(df.columns)
    return df


if __name__ == "__main__":
    df = extract_data("/Users/primeshofficial/Documents/Retail-DataWarehouse/data/raw/superstore.csv")
