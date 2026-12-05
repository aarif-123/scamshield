
import mlflow
import yaml
import subprocess
from pathlib import Path


TRACKING_URI = "http://127.0.0.1:5000"


def get_git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True
        ).strip()
    except Exception:
        return "unknown"


def run_experiment(config_path):

    config_path = Path(config_path)

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    mlflow.set_tracking_uri(TRACKING_URI)

    experiment_name = config["experiment"]["name"]
    mlflow.set_experiment(experiment_name)

    run_name = config["experiment"]["run_name"]

    with mlflow.start_run(run_name=run_name):

        mlflow.log_params(config["model"])
        mlflow.log_params(config["training"])

        mlflow.set_tags({
            "dataset": config["dataset"]["name"],
            "dataset_version": config["dataset"]["version"],
            "git_commit": get_git_commit(),
            "config_file": str(config_path),
            "experiment_stage": "baseline"
        })

        mlflow.log_artifact(str(config_path))

        print("Experiment metadata logged successfully.")


if __name__ == "__main__":
    run_experiment("configs/gru.yaml")
