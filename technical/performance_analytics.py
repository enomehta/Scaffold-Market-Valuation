"""Quantitative Performance Evaluation.

SMV measures forecast performance through statistical error metrics and
directional accuracy. These measurements support systematic model
comparison across historical and prospective observations.

Illustrative implementation adapted from SMV; AI-assisted development.
"""
import numpy as np


def evaluate_forecasts(actual, predicted):
    actual = np.asarray(actual)
    predicted = np.asarray(predicted)
    errors = actual - predicted

    return {
        "mae": np.mean(np.abs(errors)),
        "rmse": np.sqrt(np.mean(errors ** 2)),
        "directional_accuracy": np.mean(
            (actual > 0) == (predicted > 0)
        )
    }
