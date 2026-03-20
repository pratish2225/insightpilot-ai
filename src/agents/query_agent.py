import pandas as pd
from src.tools.data_loader import load_dataset


def answer_question(question):

    df = load_dataset()

    question = question.lower()

    if "highest sales region" in question or "sales by region" in question:

        result = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

        return f"The region with highest sales is {result.index[0]}."

    if "most profitable category" in question:

        result = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

        return f"The most profitable category is {result.index[0]}."

    if "top product" in question:

        result = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False)

        return f"The top selling product is {result.index[0]}."

    return "I couldn't understand the question yet. Try asking about sales, region, category or products."