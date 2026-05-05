"""
Description:
    Trains machine learning models and logs experiments.

Notes:
    - All training runs must be logged using MLflow
"""

import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestRegressor


def train_model(X, y):
    """
    Train a machine learning model.

    Args:
        X: Feature matrix
        y: Target variable

    Returns:
        model: Trained model
    """
    with mlflow.start_run():
        model = RandomForestRegressor(n_estimators=100)

        model.fit(X, y)

        score = model.score(X, y)

        mlflow.log_param("n_estimators", 100)
        mlflow.log_metric("train_score", score)
        mlflow.sklearn.log_model(model, "model")

    return model
