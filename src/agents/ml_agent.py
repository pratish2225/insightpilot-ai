from src.tools.ml_tools import train_profit_prediction_model, predict_profit


def run_ml_analysis():
    """
    Agent responsible for machine learning modeling
    """

    print("\n--- MACHINE LEARNING AGENT ---\n")

    print("Training profit prediction model...\n")

    result = train_profit_prediction_model()

    print("Model trained successfully")

    print("\nModel Mean Squared Error:")
    print(result["mse"])

    print("\nRunning example prediction...")

    prediction = predict_profit(
        sales=200,
        discount=0.2,
        quantity=3
    )

    print("\nPredicted Profit:", prediction)