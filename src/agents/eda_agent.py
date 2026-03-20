from src.tools.analysis_tools import (
    sales_by_region,
    profit_by_category,
    discount_impact_on_profit,
    top_products_by_sales
)


def run_eda_analysis():
    """
    Agent responsible for exploratory data analysis
    """

    print("\n--- EDA ANALYSIS AGENT ---\n")

    print("Sales by Region:")
    print(sales_by_region())

    print("\nProfit by Category:")
    print(profit_by_category())

    print("\nDiscount Impact on Profit:")
    print(discount_impact_on_profit())

    print("\nTop Products by Sales:")
    print(top_products_by_sales())