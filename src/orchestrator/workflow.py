from src.agents.data_agent import run_data_understanding
from src.agents.eda_agent import run_eda_analysis
from src.agents.ml_agent import run_ml_analysis
from src.agents.insight_agent import generate_business_insights
from src.agents.decision_agent import generate_decision_recommendations


def run_autonomous_data_scientist():
    """
    Main workflow that orchestrates all agents
    """

    print("\n==============================")
    print("AUTONOMOUS AI DATA SCIENTIST")
    print("==============================\n")

    # Step 1: Understand dataset
    run_data_understanding()

    # Step 2: Perform EDA
    run_eda_analysis()

    # Step 3: Train ML model
    run_ml_analysis()

    # Step 4: Generate insights
    generate_business_insights()

    # Step 5: Generate decisions
    generate_decision_recommendations()

    print("\n==============================")
    print("ANALYSIS COMPLETE")
    print("==============================")