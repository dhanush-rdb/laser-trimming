"""
Description:
    Streamlit UI for interacting with the prediction system.

Notes:
    - Keep UI simple and user-friendly
"""

import streamlit as st


def main():
    """
    Run the Streamlit application.
    """
    st.title("Laser Trim Prediction")

    pt = st.number_input("Pre-Test Resistance (PT)", value=0.0)
    feature = st.number_input("Additional Feature", value=0.0)

    if st.button("Predict"):
        # Placeholder prediction logic
        prediction = pt * 1.01

        st.success(f"Predicted Correction Value: {prediction}")


if __name__ == "__main__":
    main()
