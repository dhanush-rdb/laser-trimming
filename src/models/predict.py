"""
Description:
    Handles model inference and predictions.

Notes:
    - Must match training feature format
"""


def predict(model, input_data):
    """
    Generate predictions using trained model.

    Args:
        model: Trained model
        input_data: Input features

    Returns:
        predictions
    """
    return model.predict(input_data)
