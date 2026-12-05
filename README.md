# ScamShield-AI

A comprehensive AI system for scam detection and prevention.

## Overview

This project implements various machine learning models including GRU, LSTM, Transformer, and Hierarchical Transformer for detecting fraudulent messages and schemes.

## Structure

- `configs/` - Model configuration files (YAML)
- `data/` - Raw, interim, and processed datasets
- `notebooks/` - Jupyter notebooks for exploration and analysis
- `src/` - Source code for data processing, features, models, training, and evaluation
- `experiments/` - Baselines, architecture comparison, and ablation studies
- `reports/` - Dataset analysis, figures, and results
- `mlruns/` - MLflow tracking records
- `checkpoints/` - Model checkpoint weights

## Getting Started

1. Install dependencies: `conda env create -f environment.yml`
2. Activate the environment: `conda activate scamshield-ai`
3. Run experiments using the source code in `src/`

## Configuration

Model configurations are stored in `configs/` as YAML files:
- `gru.yaml` - GRU model settings
- `lstm.yaml` - LSTM model settings
- `transformer.yaml` - Transformer model settings
- `hierarchical_transformer.yaml` - Hierarchical Transformer settings
