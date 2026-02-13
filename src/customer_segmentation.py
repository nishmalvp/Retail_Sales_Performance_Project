import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def customer_segmentation():
    df = pd.read_csv("data/processed/cleaned_retail_sales.csv")

    customer = df.groupby('Customer ID').agg({
        'Total_Sales':'sum',
        'Quantity':'sum',
        'Transaction ID':'count'
    }).reset_index()

    scaler = StandardScaler()
    scaled = scaler.fit_transform(customer[['Total_Sales','Quantity','Transaction ID']])

    kmeans = KMeans(n_clusters=4, random_state=42)
    customer['Segment'] = kmeans.fit_predict(scaled)

    customer.to_csv("data/processed/customer_segments.csv", index=False)
    print("✔ Customer Segmentation Completed")
