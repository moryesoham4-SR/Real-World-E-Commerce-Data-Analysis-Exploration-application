import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_ecommerce_dataset(n_records=800, output_path="data/ecommerce_customer_transactions.csv"):
    np.random.seed(42)
    
    # Base entities
    segments = ["Consumer", "Corporate", "Home Office"]
    regions = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East"]
    categories = {
        "Technology": ["Laptops", "Smartphones", "Accessories", "Monitors"],
        "Furniture": ["Chairs", "Desks", "Bookcases", "Tables"],
        "Office Supplies": ["Storage", "Paper", "Binders", "Appliances"]
    }
    
    cat_keys = list(categories.keys())
    
    records = []
    start_date = datetime(2023, 1, 1)
    
    for i in range(n_records):
        trans_id = f"TXN-{10001 + i}"
        days_offset = np.random.randint(0, 700)
        order_date = (start_date + timedelta(days=int(days_offset))).strftime("%Y-%m-%d")
        customer_id = f"CUST-{np.random.randint(100, 250)}"
        segment = np.random.choice(segments, p=[0.50, 0.30, 0.20])
        region = np.random.choice(regions, p=[0.35, 0.25, 0.20, 0.12, 0.08])
        
        cat = np.random.choice(cat_keys, p=[0.38, 0.32, 0.30])
        sub_cat = np.random.choice(categories[cat])
        
        # Base pricing per category
        if cat == "Technology":
            unit_price = np.random.uniform(150, 1200)
            qty = np.random.randint(1, 6)
        elif cat == "Furniture":
            unit_price = np.random.uniform(80, 600)
            qty = np.random.randint(1, 8)
        else:
            unit_price = np.random.uniform(15, 180)
            qty = np.random.randint(1, 15)
            
        sales = round(unit_price * qty, 2)
        discount = round(np.random.choice([0.0, 0.05, 0.10, 0.15, 0.20, 0.30], p=[0.35, 0.20, 0.20, 0.12, 0.08, 0.05]), 2)
        
        # Profit margin depends on category and discount
        base_margin = {"Technology": 0.28, "Furniture": 0.18, "Office Supplies": 0.22}[cat]
        effective_margin = base_margin - (discount * 1.2) + np.random.normal(0, 0.05)
        profit = round(sales * effective_margin, 2)
        
        shipping_cost = round(sales * 0.04 + np.random.uniform(5, 25), 2)
        delivery_days = int(np.clip(np.random.normal(5, 2), 1, 14))
        rating = round(np.clip(np.random.normal(4.2 - (delivery_days / 15), 0.7), 1.0, 5.0), 1)
        
        records.append({
            "Transaction_ID": trans_id,
            "Order_Date": order_date,
            "Customer_ID": customer_id,
            "Customer_Segment": segment,
            "Region": region,
            "Product_Category": cat,
            "Sub_Category": sub_cat,
            "Sales_Amount": sales,
            "Quantity": qty,
            "Discount_Rate": discount,
            "Profit": profit,
            "Shipping_Cost": shipping_cost,
            "Delivery_Time_Days": delivery_days,
            "Customer_Rating": rating
        })
        
    df = pd.DataFrame(records)
    
    # 1. Introduce Duplicates (25 duplicate rows)
    dup_indices = np.random.choice(df.index, size=25, replace=False)
    duplicates = df.loc[dup_indices].copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # 2. Introduce Missing Values (approx 4-7% in specific columns)
    cols_missing = ["Customer_Segment", "Discount_Rate", "Customer_Rating", "Delivery_Time_Days", "Shipping_Cost"]
    for col in cols_missing:
        mask = np.random.rand(len(df)) < 0.06
        df.loc[mask, col] = np.nan
        
    df.to_csv(output_path, index=False)
    print(f"Generated dataset with {len(df)} rows (including duplicates) saved to {output_path}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print("Missing values per column:")
    print(df.isnull().sum())
    return df

if __name__ == "__main__":
    generate_ecommerce_dataset(800, "C:/Users/HP/.gemini/antigravity/scratch/real-world-data-analysis/data/ecommerce_customer_transactions.csv")
