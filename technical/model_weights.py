"""Model Weighting Architecture.

SMV evaluates companies across seven fundamental financial dimensions.
Each dimension receives a weighting that determines its relative
contribution to the model's analysis. Numerical allocations are PRIVATE
and intentionally withheld from this public implementation.

Illustrative implementation adapted from SMV; AI-assisted development.
"""

PRIVATE = "PRIVATE"

FEATURE_WEIGHTS = {
    "valuation": PRIVATE,
    "revenue_growth": PRIVATE,
    "profitability": PRIVATE,
    "return_on_invested_capital": PRIVATE,
    "free_cash_flow": PRIVATE,
    "capital_intensity": PRIVATE,
    "financial_leverage": PRIVATE
}


def normalize_weights(weights):
    """Normalize supplied numerical weights to a total of 100%."""
    total = sum(weights.values())
    return {
        feature: weight / total
        for feature, weight in weights.items()
    }
