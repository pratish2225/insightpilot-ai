import pandas as pd
from .data_loader import load_dataset


def sales_by_region():
    """
    Calculate total sales by region
    """
    df = load_dataset()

    result = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

    return result


def profit_by_category():
    """
    Calculate total profit by category
    """
    df = load_dataset()

    result = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

    return result


def discount_impact_on_profit():
    """
    Analyze relationship between discount and profit
    """
    df = load_dataset()

    result = df.groupby("Discount")["Profit"].mean()

    return result


def top_products_by_sales(n=10):
    """
    Find top products by total sales
    """
    df = load_dataset()

    result = (
        df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )

    return result