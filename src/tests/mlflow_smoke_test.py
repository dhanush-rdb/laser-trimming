"""
Description:
    Runs a basic MLflow smoke test to verify experiment tracking functionality.
    Logs dummy parameters and metrics to ensure MLflow is correctly configured.

Notes:
    - This is a lightweight validation script for MLflow setup.
    - Should be run before integrating MLflow into training pipelines.
"""

import mlflow
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def run_mlflow_smoke_test() -> None:
    """
    Execute a simple MLflow run with dummy parameters and metrics.

    Logs:
        - Parameters: test_mode, version
        - Metrics: accuracy, loss
    """
    try:
        # FORCE tracking location
        mlflow.set_tracking_uri("file:./mlruns")

        # Set experiment name
        mlflow.set_experiment("smoke_test")

        with mlflow.start_run():
            # Log parameters
            mlflow.log_param("test_mode", True)
            mlflow.log_param("version", "v1")

            # Log metrics
            mlflow.log_metric("accuracy", 0.95)
            mlflow.log_metric("loss", 0.05)

            logger.info("MLflow smoke test completed successfully")

    except Exception as e:
        logger.error(f"MLflow smoke test failed: {str(e)}")


if __name__ == "__main__":
    # Test script for validation
    run_mlflow_smoke_test()
