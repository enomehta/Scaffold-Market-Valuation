"""Forecast Generation.

SMV incorporates historical competitor outcomes into a forward-looking
return estimate. Observations with greater financial similarity receive
greater influence within the forecasting framework.

Illustrative implementation adapted from SMV; AI-assisted development.
"""
import numpy as np


def generate_forecast(scaffolds):
    similarities = [
        scaffold["similarity"]
        for scaffold in scaffolds
    ]
    historical_returns = [
        scaffold["realized_return"]
        for scaffold in scaffolds
    ]
    return np.average(
        historical_returns,
        weights=similarities
    )
