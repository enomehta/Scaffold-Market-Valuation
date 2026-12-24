"""Financial Feature Engineering.

SMV transforms reported financial information into measurable indicators
of corporate performance. These indicators support financial comparisons
across companies of different sizes.

Illustrative implementation adapted from SMV; AI-assisted development.
"""


def calculate_features(financials):
    return {
        "revenue_growth": (
            financials["revenue"] /
            financials["previous_revenue"] - 1
        ),
        "operating_margin": (
            financials["operating_income"] /
            financials["revenue"]
        ),
        "free_cash_flow": (
            financials["operating_cash_flow"] -
            financials["capital_expenditure"]
        )
    }
