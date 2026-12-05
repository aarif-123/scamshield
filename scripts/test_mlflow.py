
import mlflow
import platform
# import torch

# Connect to local MLflow server
mlflow.set_tracking_uri("http://127.0.0.1:5000")

# Create or select experiment
mlflow.set_experiment("ScamShield-Architecture-Experiments")

with mlflow.start_run(run_name="GRU-Setup-Test"):

    mlflow.log_params({
        "architecture": "GRU",
        "hidden_size": 128,
        "num_layers": 1,
        "learning_rate": 0.001,
        "dataset": "ICFD-31k",
        "stage": "environment_validation"
    })

    mlflow.log_metrics({
        "test_metric": 0.95,
        "test_loss": 0.12
    })

        # "pytorch_version": torch.__version__,
    mlflow.log_params({
        "python_version": platform.python_version(),
        # "cuda_available": torch.cuda.is_available()
    })

    with open("experiment_notes.txt", "w") as f:
        f.write("First MLflow tracking setup validation.")

    mlflow.log_artifact("experiment_notes.txt")

    print("Experiment logged successfully!")
