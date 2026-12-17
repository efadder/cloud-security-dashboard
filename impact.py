"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    best = rows[0]
    values = best["metrics"]
    return {
        "First feasible option by objective": best["subject"],
        "Annual control spend (USD)": values["investment"],
        "Expected annual total (USD)": values["total"],
        "Probability above loss limit": f'{values["probability_over_limit"]:.2%}',
    }


GUIDANCE = (
    "Compare spending, expected annual cost and the chance of exceeding the same loss "
    "limit. Revisit the event assumptions before choosing a portfolio."
)


def validate_pair(before, after):
    def scope(data):
        return (data["scenarios"], data["controls"], data["loss_limit"])

    if scope(before) != scope(after):
        raise ValueError("Keep the loss scenarios, controls and loss limit fixed for this comparison")
