"""
Real-World E-Commerce Analytics Engine
Comprehensive data processing, cleaning, filtering, sorting, grouping, and aggregation module.
"""

from typing import Dict, List, Tuple, Any
import numpy as np
import pandas as pd


class RealWorldDataProcessor:
    """
    Modular processor for cleaning, transforming, and analyzing real-world transactional datasets.
    """

    NUMERIC_COLUMNS = [
        "Sales_Amount", "Quantity", "Discount_Rate", "Profit",
        "Shipping_Cost", "Delivery_Time_Days", "Customer_Rating"
    ]

    def __init__(self, filepath: str = None, df: pd.DataFrame = None):
        self.raw_df: pd.DataFrame = pd.DataFrame()
        self.cleaned_df: pd.DataFrame = pd.DataFrame()
        self.audit_report: Dict[str, Any] = {}

        if filepath:
            self.load_data(filepath)
        elif df is not None:
            self.raw_df = df.copy()
            self.cleaned_df = df.copy()

    def load_data(self, filepath: str) -> pd.DataFrame:
        """Load dataset and parse dates."""
        self.raw_df = pd.read_csv(filepath)
        self.cleaned_df = self.raw_df.copy()
        return self.raw_df

    def audit_quality(self) -> Dict[str, Any]:
        """
        Identify missing values, duplicates, and data types in the raw dataset.
        """
        duplicates_count = int(self.raw_df.duplicated().sum())
        total_rows = len(self.raw_df)
        
        missing_counts = self.raw_df.isnull().sum()
        missing_pcts = (missing_counts / total_rows) * 100
        
        missing_df = pd.DataFrame({
            "Missing_Count": missing_counts,
            "Percentage": missing_pcts.round(2),
            "Data_Type": self.raw_df.dtypes
        })
        missing_summary = missing_df[missing_df["Missing_Count"] > 0].sort_values(
            by="Missing_Count", ascending=False
        )

        self.audit_report = {
            "Total_Rows": total_rows,
            "Total_Columns": len(self.raw_df.columns),
            "Duplicate_Rows": duplicates_count,
            "Duplicate_Percentage": round((duplicates_count / total_rows) * 100, 2),
            "Missing_Summary": missing_summary
        }
        return self.audit_report

    def clean_data(self) -> pd.DataFrame:
        """
        Perform complete data cleaning:
        1. Remove duplicate records.
        2. Impute categorical missing values using Mode.
        3. Impute numerical missing values using Median (NumPy/Pandas).
        4. Convert Order_Date to datetime and engineer temporal & financial features.
        """
        # Step 1: Remove duplicates
        df = self.raw_df.drop_duplicates().copy()

        # Step 2: Handle categorical missing values (Customer_Segment)
        if "Customer_Segment" in df.columns:
            mode_segment = df["Customer_Segment"].mode()[0]
            df["Customer_Segment"] = df["Customer_Segment"].fillna(mode_segment)

        # Step 3: Handle numerical missing values using Median
        for col in ["Discount_Rate", "Shipping_Cost", "Delivery_Time_Days", "Customer_Rating"]:
            if col in df.columns:
                med_val = float(np.nanmedian(df[col].to_numpy()))
                df[col] = df[col].fillna(round(med_val, 2))

        # Step 4: Datetime conversion and Feature Engineering
        df["Order_Date"] = pd.to_datetime(df["Order_Date"])
        df["Order_Year"] = df["Order_Date"].dt.year
        df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
        df["Quarter"] = df["Order_Date"].dt.to_period("Q").astype(str)
        
        # Financial metrics
        df["Profit_Margin_Pct"] = np.round((df["Profit"] / df["Sales_Amount"]) * 100, 2)
        df["Is_Profitable"] = np.where(df["Profit"] >= 0, "Profitable", "Loss-Making")

        self.cleaned_df = df
        return self.cleaned_df

    def filter_and_slice(self) -> Dict[str, pd.DataFrame]:
        """
        Demonstrate advanced Pandas filtering and slicing:
        - High-value transactions (Sales > $1000)
        - Loss-making orders (Profit < 0)
        - Top rated orders (Rating >= 4.5) with fast delivery (<= 3 days)
        """
        high_value = self.cleaned_df[self.cleaned_df["Sales_Amount"] > 1000.0]
        unprofitable = self.cleaned_df[self.cleaned_df["Profit"] < 0.0]
        delighted_customers = self.cleaned_df[
            (self.cleaned_df["Customer_Rating"] >= 4.5) & (self.cleaned_df["Delivery_Time_Days"] <= 3)
        ]

        return {
            "High_Value_Orders": high_value,
            "Unprofitable_Orders": unprofitable,
            "Delighted_Fast_Delivery": delighted_customers
        }

    def sort_data(self, by: str = "Profit", ascending: bool = False, n: int = 10) -> pd.DataFrame:
        """Sort data by specified column and return top n records."""
        return self.cleaned_df.sort_values(by=by, ascending=ascending).head(n)

    def group_and_aggregate_by_category(self) -> pd.DataFrame:
        """
        Group by Product Category and calculate multi-metric aggregations:
        Total Sales, Total Profit, Average Margin, Total Quantity, Avg Rating.
        """
        agg = self.cleaned_df.groupby("Product_Category").agg(
            Transaction_Count=("Transaction_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
            Avg_Profit_Margin=("Profit_Margin_Pct", "mean"),
            Total_Quantity=("Quantity", "sum"),
            Avg_Customer_Rating=("Customer_Rating", "mean")
        ).round(2)
        
        agg["Profit_Ratio"] = np.round((agg["Total_Profit"] / agg["Total_Sales"]) * 100, 2)
        return agg.sort_values(by="Total_Sales", ascending=False)

    def group_and_aggregate_by_region(self) -> pd.DataFrame:
        """
        Group by Geographic Region and calculate sales, profit, shipping costs, and delivery times.
        """
        agg = self.cleaned_df.groupby("Region").agg(
            Transaction_Count=("Transaction_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
            Avg_Discount=("Discount_Rate", "mean"),
            Avg_Shipping_Cost=("Shipping_Cost", "mean"),
            Avg_Delivery_Days=("Delivery_Time_Days", "mean")
        ).round(2)
        
        return agg.sort_values(by="Total_Profit", ascending=False)

    def group_and_aggregate_by_segment(self) -> pd.DataFrame:
        """
        Group by Customer Segment to analyze purchasing behavior and revenue generation.
        """
        agg = self.cleaned_df.groupby("Customer_Segment").agg(
            Total_Orders=("Transaction_ID", "count"),
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
            Avg_Basket_Size=("Quantity", "mean"),
            Avg_Rating=("Customer_Rating", "mean")
        ).round(2)

        return agg.sort_values(by="Total_Sales", ascending=False)

    def group_and_aggregate_time_series(self) -> pd.DataFrame:
        """
        Group by Year-Month to track sales and profit trends over time.
        """
        monthly = self.cleaned_df.groupby("Year_Month").agg(
            Total_Sales=("Sales_Amount", "sum"),
            Total_Profit=("Profit", "sum"),
            Order_Count=("Transaction_ID", "count"),
            Avg_Rating=("Customer_Rating", "mean")
        ).round(2).reset_index()

        return monthly.sort_values(by="Year_Month")

    def compute_correlation_matrix(self) -> pd.DataFrame:
        """
        Compute Pearson correlation matrix across numerical variables using NumPy.
        """
        numeric_cols = ["Sales_Amount", "Quantity", "Discount_Rate", "Profit", 
                        "Shipping_Cost", "Delivery_Time_Days", "Customer_Rating", "Profit_Margin_Pct"]
        
        data_matrix = self.cleaned_df[numeric_cols].to_numpy()
        corr_matrix = np.corrcoef(data_matrix, rowvar=False)
        return pd.DataFrame(np.round(corr_matrix, 3), index=numeric_cols, columns=numeric_cols)

    def get_executive_summary(self) -> Dict[str, Any]:
        """
        Generate high-level qualitative and quantitative summary of the dataset.
        """
        sales = self.cleaned_df["Sales_Amount"].to_numpy()
        profits = self.cleaned_df["Profit"].to_numpy()
        ratings = self.cleaned_df["Customer_Rating"].to_numpy()
        delivery = self.cleaned_df["Delivery_Time_Days"].to_numpy()
        discounts = self.cleaned_df["Discount_Rate"].to_numpy()

        # Correlation between discounts and profit margin
        margins = self.cleaned_df["Profit_Margin_Pct"].to_numpy()
        corr_disc_margin = np.corrcoef(discounts, margins)[0, 1]
        
        # Correlation between delivery days and customer rating
        corr_deliv_rating = np.corrcoef(delivery, ratings)[0, 1]

        total_rev = float(np.sum(sales))
        total_prof = float(np.sum(profits))
        net_margin = (total_prof / total_rev) * 100

        profitable_orders_pct = (np.sum(profits >= 0) / len(profits)) * 100

        cat_summary = self.group_and_aggregate_by_category()
        top_cat = cat_summary.index[0]
        most_profitable_cat = cat_summary.sort_values(by="Total_Profit", ascending=False).index[0]

        return {
            "Cleaned_Transactions": len(self.cleaned_df),
            "Total_Revenue_USD": round(total_rev, 2),
            "Total_Profit_USD": round(total_prof, 2),
            "Net_Profit_Margin_Pct": round(net_margin, 2),
            "Profitable_Orders_Pct": round(profitable_orders_pct, 2),
            "Mean_Order_Value": round(float(np.mean(sales)), 2),
            "Median_Order_Value": round(float(np.median(sales)), 2),
            "Average_Customer_Rating": round(float(np.mean(ratings)), 2),
            "Top_Revenue_Category": top_cat,
            "Top_Profitable_Category": most_profitable_cat,
            "Correlation_Discount_vs_Margin": round(float(corr_disc_margin), 3),
            "Correlation_Delivery_vs_Rating": round(float(corr_deliv_rating), 3)
        }
