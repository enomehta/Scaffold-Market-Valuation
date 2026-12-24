"""Historical Scaffold Eligibility.

SMV identifies historical financial observations from verified competitors.
Chronological restrictions ensure that each observation's realized outcome
was available before the corresponding forecast date.

Illustrative implementation adapted from SMV; AI-assisted development.
"""


def eligible_scaffolds(target, history):
    return [
        observation
        for observation in history
        if observation["company"] != target["company"]
        and observation["outcome_date"] < target["date"]
        and observation["verified_competitor"]
    ]
