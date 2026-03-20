from src.tools.ml_tools import train_profit_prediction_model, predict_profit

print("Training ML model...")

result = train_profit_prediction_model()

print("\nModel trained successfully")

print("\nModel MSE:")
print(result["mse"])

print("\nExample Prediction:")

profit_prediction = predict_profit(
    sales=200,
    discount=0.2,
    quantity=3
)

print("Predicted Profit:", profit_prediction)