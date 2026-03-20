from src.tools.analysis_tools import sales_by_region, profit_by_category


def generate_decision_recommendations():
    """
    Agent responsible for generating strategic business decisions
    """

    print("\n--- DECISION INTELLIGENCE AGENT ---\n")

    region_sales = sales_by_region()
    category_profit = profit_by_category()

    top_region = region_sales.idxmax()
    low_region = region_sales.idxmin()

    top_category = category_profit.idxmax()
    low_category = category_profit.idxmin()

    print("Strategic Recommendations:\n")

    print(f"• Increase marketing investment in the {top_region} region to maximize revenue.")

    print(f"• Investigate poor performance in the {low_region} region and adjust strategy.")

    print(f"• Focus product strategy on {top_category} category which generates the highest profit.")

    print(f"• Review pricing and discount strategies for {low_category} category to improve margins.")

    print("• Monitor discount levels to avoid unnecessary profit loss.")