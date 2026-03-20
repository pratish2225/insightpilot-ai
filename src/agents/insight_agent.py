from src.tools.analysis_tools import sales_by_region, profit_by_category


def generate_business_insights():
    """
    Agent responsible for generating insights from analysis
    """

    print("\n--- INSIGHT AGENT ---\n")

    region_sales = sales_by_region()
    category_profit = profit_by_category()

    top_region = region_sales.idxmax()
    top_category = category_profit.idxmax()

    print("Key Business Insights:\n")

    print(f"• The region generating the highest sales is: {top_region}")

    print(f"• The most profitable product category is: {top_category}")

    print("• High discount levels may reduce overall profit margins.")

    print("• Monitoring discount strategies can improve profitability.")