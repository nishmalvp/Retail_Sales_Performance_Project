import pandas as pd

def feature_engineering():
    df = pd.read_csv("data/processed/cleaned_retail_sales.csv")

    df['Total_Sales'] = df['Quantity'] * df['Price per Unit']

    bins = [0,18,25,35,45,55,100]
    labels = ['<18','18-25','26-35','36-45','46-55','55+']
    df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

    df['Year'] = pd.to_datetime(df['Date']).dt.year
    df['Month'] = pd.to_datetime(df['Date']).dt.month
    df['Month_Name'] = pd.to_datetime(df['Date']).dt.month_name()

    # Aggregations
    df.groupby(['Year','Month','Month_Name'])['Total_Sales'].sum().reset_index() \
      .to_csv("data/processed/monthly_sales.csv", index=False)

    df.groupby('Product Category')['Total_Sales'].sum().reset_index() \
      .to_csv("data/processed/category_sales.csv", index=False)

    df.groupby('Gender')['Total_Sales'].sum().reset_index() \
      .to_csv("data/processed/gender_sales.csv", index=False)

    df.to_csv("data/processed/cleaned_retail_sales.csv", index=False)
    print("✔ Feature Engineering Completed")
