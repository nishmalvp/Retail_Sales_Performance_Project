import pandas as pd
from sklearn.linear_model import LinearRegression

def sales_forecast():
    df = pd.read_csv("data/processed/monthly_sales.csv")
    df['Index'] = range(len(df))

    X = df[['Index']]
    y = df['Total_Sales']

    model = LinearRegression()
    model.fit(X, y)

    future_index = pd.DataFrame({'Index': range(len(df), len(df)+6)})
    predictions = model.predict(future_index)

    forecast = pd.DataFrame({
        'Future_Month_Index': future_index['Index'],
        'Predicted_Sales': predictions
    })

    forecast.to_csv("data/processed/future_sales_forecast.csv", index=False)
    print("✔ Sales Forecasting Completed")
