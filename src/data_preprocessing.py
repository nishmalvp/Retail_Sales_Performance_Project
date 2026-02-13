import pandas as pd

def preprocess_data():
    df = pd.read_csv("data/raw/Retail_Sales_Dataset_(1).csv")

    df.drop_duplicates(inplace=True)

    df['Age'].fillna(df['Age'].median(), inplace=True)
    df['Gender'].fillna(df['Gender'].mode()[0], inplace=True)

    df['Date'] = pd.to_datetime(df['Date'])

    df.to_csv("data/processed/cleaned_retail_sales.csv", index=False)
    print("✔ Data Preprocessing Completed")
