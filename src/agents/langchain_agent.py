from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
from langchain.agents import initialize_agent
from langchain.tools import Tool
from langchain_openai import ChatOpenAI

from src.tools.analysis_tools import sales_by_region, profit_by_category
from src.tools.ml_tools import predict_profit

# Define tools
tools = [

    Tool(
        name="SalesByRegion",
        func=sales_by_region,
        description="Returns total sales by region"
    ),

    Tool(
        name="ProfitByCategory",
        func=profit_by_category,
        description="Returns total profit by category"
    ),

    Tool(
        name="PredictProfit",
        func=lambda x: predict_profit(200,0.2,3),
        description="Predict profit based on sales, discount, quantity"
    )

]

# Create LLM
llm = ChatOpenAI(model="gpt-4o-mini")

# Initialize agent
agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True
)


def ask_agent(question):

    result = agent.run(question)

    return result