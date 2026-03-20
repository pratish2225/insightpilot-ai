import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

from .data_loader import load_dataset


def train_profit_prediction_model():
    """
    Train ML model to predict profit
    """

    df = load_dataset()

    # Select features
    features = df[["Sales", "Discount", "Quantity"]]

    target = df["Profit"]

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42
    )

    # Train model
    model = RandomForestRegressor()

    model.fit(X_train, y_train)

    # Evaluate
    predictions = model.predict(X_test)

    mse = mean_squared_error(y_test, predictions)

    return {
        "model": model,
        "mse": mse
    }


def predict_profit(sales, discount, quantity):
    """
    Predict profit using trained model
    """

    result = train_profit_prediction_model()

    model = result["model"]

    prediction = model.predict([[sales, discount, quantity]])

    return prediction[0]