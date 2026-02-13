from src.data_preprocessing import preprocess_data
from src.feature_engineering import feature_engineering
from src.predictive_analytics import sales_forecast
from src.customer_segmentation import customer_segmentation

if __name__ == "__main__":
    preprocess_data()
    feature_engineering()
    sales_forecast()
    customer_segmentation()
    print("✅ Retail Sales Project Pipeline Completed Successfully")
