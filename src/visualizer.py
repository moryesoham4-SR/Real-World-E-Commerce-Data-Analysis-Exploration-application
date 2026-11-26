"""
Real-World E-Commerce Analytics - Data Visualizer
Generates high-resolution Matplotlib charts analyzing patterns and relationships.
"""

import os
from typing import List, Optional
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


class ECommerceVisualizer:
    """
    Visualization engine creating publication-grade Matplotlib charts.
    """

    def __init__(self, output_dir: str = "outputs/plots"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
        plt.rcParams["font.family"] = "sans-serif"
        plt.rcParams["font.size"] = 10

    def plot_sales_profit_by_category(self, cat_df: pd.DataFrame, filename: str = "sales_profit_by_category.png") -> str:
        """
        Grouped bar chart comparing Total Sales and Total Profit across Product Categories.
        """
        fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
        
        categories = cat_df.index.tolist()
        x = np.arange(len(categories))
        width = 0.35

        sales = cat_df["Total_Sales"].values
        profit = cat_df["Total_Profit"].values

        bars1 = ax.bar(x - width/2, sales, width, label="Total Sales ($)", color="#2980b9", edgecolor="black", alpha=0.9)
        bars2 = ax.bar(x + width/2, profit, width, label="Total Profit ($)", color="#27ae60", edgecolor="black", alpha=0.9)

        # Labels
        for bar in bars1:
            h = bar.get_height()
            ax.annotate(f"${h:,.0f}", (bar.get_x() + bar.get_width()/2, h),
                        xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold")
        for bar in bars2:
            h = bar.get_height()
            ax.annotate(f"${h:,.0f}", (bar.get_x() + bar.get_width()/2, h),
                        xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold")

        ax.set_title("Total Sales & Profit by Product Category", fontsize=14, fontweight="bold", pad=15)
        ax.set_xticks(x)
        ax.set_xticklabels(categories, fontsize=11, fontweight="bold")
        ax.set_ylabel("USD ($)", fontsize=11, fontweight="bold")
        ax.legend(frameon=True, loc="upper right")
        ax.grid(axis="y", linestyle="--", alpha=0.6)

        plt.tight_layout()
        save_path = os.path.join(self.output_dir, filename)
        fig.savefig(save_path)
        plt.close(fig)
        return save_path

    def plot_discount_vs_profit_margin(self, df: pd.DataFrame, filename: str = "discount_vs_profit_margin.png") -> str:
        """
        Scatter plot and regression trendline showing elasticity between Discount Rate and Profit Margin.
        """
        fig, ax = plt.subplots(figsize=(8, 5.5), dpi=300)

        x = df["Discount_Rate"].to_numpy()
        y = df["Profit_Margin_Pct"].to_numpy()

        # Color-code by profit / loss
        profitable_mask = y >= 0
        ax.scatter(x[profitable_mask] * 100, y[profitable_mask], color="#27ae60", alpha=0.6, s=40, label="Profitable")
        ax.scatter(x[~profitable_mask] * 100, y[~profitable_mask], color="#e74c3c", alpha=0.6, s=40, label="Loss-Making")

        # Trendline
        m, b = np.polyfit(x * 100, y, 1)
        corr = np.corrcoef(x, y)[0, 1]
        x_vals = np.linspace(0, 35, 100)
        ax.plot(x_vals, m * x_vals + b, color="#2c3e50", linewidth=2.2, label=f"Trendline (r = {corr:.2f})")

        ax.axhline(0, color="black", linestyle="--", linewidth=1, alpha=0.7)
        ax.set_title("Relationship: Discount Rate vs Profit Margin (%)", fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel("Discount Rate (%)", fontsize=11, fontweight="bold")
        ax.set_ylabel("Profit Margin (%)", fontsize=11, fontweight="bold")
        ax.legend(loc="upper right", frameon=True)
        ax.grid(True, linestyle="--", alpha=0.6)

        plt.tight_layout()
        save_path = os.path.join(self.output_dir, filename)
        fig.savefig(save_path)
        plt.close(fig)
        return save_path

    def plot_monthly_sales_trend(self, monthly_df: pd.DataFrame, filename: str = "monthly_sales_trend.png") -> str:
        """
        Dual-axis or stacked time-series line chart tracking monthly Sales and Profit over time.
        """
        fig, ax1 = plt.subplots(figsize=(10, 5), dpi=300)

        months = monthly_df["Year_Month"].values
        sales = monthly_df["Total_Sales"].values
        profit = monthly_df["Total_Profit"].values

        ax1.plot(range(len(months)), sales, color="#2980b9", marker="o", linewidth=2.2, label="Monthly Sales ($)")
        ax1.set_ylabel("Sales Revenue ($)", color="#2980b9", fontsize=11, fontweight="bold")
        ax1.tick_params(axis="y", labelcolor="#2980b9")
        ax1.set_xticks(range(len(months)))
        ax1.set_xticklabels(months, rotation=45, ha="right", fontsize=9)

        ax2 = ax1.twinx()
        ax2.plot(range(len(months)), profit, color="#27ae60", marker="s", linewidth=2.2, linestyle="--", label="Monthly Profit ($)")
        ax2.set_ylabel("Net Profit ($)", color="#27ae60", fontsize=11, fontweight="bold")
        ax2.tick_params(axis="y", labelcolor="#27ae60")

        # Unified title
        ax1.set_title("E-Commerce Monthly Sales & Profitability Trends", fontsize=14, fontweight="bold", pad=15)
        ax1.grid(axis="x", linestyle="--", alpha=0.5)

        plt.tight_layout()
        save_path = os.path.join(self.output_dir, filename)
        fig.savefig(save_path)
        plt.close(fig)
        return save_path

    def plot_delivery_time_vs_rating(self, df: pd.DataFrame, filename: str = "delivery_time_vs_rating.png") -> str:
        """
        Bar / Box representation of Average Customer Rating across Delivery Days.
        """
        fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=300)

        grouped = df.groupby("Delivery_Time_Days")["Customer_Rating"].agg(["mean", "count"]).reset_index()
        days = grouped["Delivery_Time_Days"].values
        ratings = grouped["mean"].values

        colors = plt.cm.RdYlGn(np.linspace(0.85, 0.2, len(days)))
        bars = ax.bar(days, ratings, color=colors, edgecolor="black", alpha=0.85)

        for bar in bars:
            h = bar.get_height()
            ax.annotate(f"{h:.2f}/5", (bar.get_x() + bar.get_width()/2, h),
                        xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8.5, fontweight="bold")

        ax.set_title("Customer Rating vs Delivery Time (Days)", fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel("Delivery Time in Days", fontsize=11, fontweight="bold")
        ax.set_ylabel("Average Rating (1-5)", fontsize=11, fontweight="bold")
        ax.set_ylim(0, 5.5)
        ax.grid(axis="y", linestyle="--", alpha=0.6)

        plt.tight_layout()
        save_path = os.path.join(self.output_dir, filename)
        fig.savefig(save_path)
        plt.close(fig)
        return save_path

    def plot_executive_dashboard(self, df: pd.DataFrame, cat_df: pd.DataFrame, monthly_df: pd.DataFrame, filename: str = "executive_dashboard.png") -> str:
        """
        Creates an executive 4-panel dashboard synthesizing all key business insights.
        """
        fig, axes = plt.subplots(2, 2, figsize=(14, 10), dpi=300)

        # 1. Top-Left: Category Sales & Profit
        categories = cat_df.index.tolist()
        x = np.arange(len(categories))
        w = 0.35
        axes[0, 0].bar(x - w/2, cat_df["Total_Sales"], w, label="Sales ($)", color="#2980b9", edgecolor="black")
        axes[0, 0].bar(x + w/2, cat_df["Total_Profit"], w, label="Profit ($)", color="#27ae60", edgecolor="black")
        axes[0, 0].set_xticks(x)
        axes[0, 0].set_xticklabels(categories, fontweight="bold")
        axes[0, 0].set_title("1. Sales & Profit by Category", fontsize=12, fontweight="bold")
        axes[0, 0].set_ylabel("USD ($)")
        axes[0, 0].legend()
        axes[0, 0].grid(axis="y", linestyle="--", alpha=0.5)

        # 2. Top-Right: Customer Segment Breakdown
        seg_summary = df.groupby("Customer_Segment")["Sales_Amount"].sum()
        colors = ["#3498db", "#9b59b6", "#1abc9c"]
        axes[0, 1].pie(seg_summary.values, labels=seg_summary.index, autopct="%1.1f%%",
                       startangle=140, colors=colors, wedgeprops=dict(edgecolor="black", linewidth=1))
        axes[0, 1].set_title("2. Revenue Share by Customer Segment", fontsize=12, fontweight="bold")

        # 3. Bottom-Left: Discount vs Profit Margin
        disc = df["Discount_Rate"].to_numpy() * 100
        margin = df["Profit_Margin_Pct"].to_numpy()
        axes[1, 0].scatter(disc, margin, color="#34495e", alpha=0.5, s=35)
        m, b = np.polyfit(disc, margin, 1)
        r = np.corrcoef(disc, margin)[0, 1]
        x_trend = np.linspace(0, 35, 50)
        axes[1, 0].plot(x_trend, m * x_trend + b, color="#e74c3c", linewidth=2, label=f"Trend (r = {r:.2f})")
        axes[1, 0].axhline(0, color="gray", linestyle="--", linewidth=1)
        axes[1, 0].set_title("3. Discount Rate vs Profit Margin (%)", fontsize=12, fontweight="bold")
        axes[1, 0].set_xlabel("Discount Rate (%)")
        axes[1, 0].set_ylabel("Profit Margin (%)")
        axes[1, 0].legend()
        axes[1, 0].grid(True, linestyle="--", alpha=0.5)

        # 4. Bottom-Right: Regional Sales Comparison
        reg_summary = df.groupby("Region")["Sales_Amount"].sum().sort_values(ascending=True)
        y_pos = np.arange(len(reg_summary))
        axes[1, 1].barh(y_pos, reg_summary.values, color="#e67e22", edgecolor="black", alpha=0.85)
        axes[1, 1].set_yticks(y_pos)
        axes[1, 1].set_yticklabels(reg_summary.index, fontweight="bold")
        axes[1, 1].set_title("4. Total Sales by Geographic Region", fontsize=12, fontweight="bold")
        axes[1, 1].set_xlabel("Total Sales ($)")
        axes[1, 1].grid(axis="x", linestyle="--", alpha=0.5)

        fig.suptitle("E-Commerce Data Analysis & Business Intelligence Dashboard", fontsize=16, fontweight="bold", y=0.99)
        plt.tight_layout()
        save_path = os.path.join(self.output_dir, filename)
        fig.savefig(save_path)
        plt.close(fig)
        return save_path
