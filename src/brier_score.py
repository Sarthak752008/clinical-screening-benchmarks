"""Brier Score calculator to quantify probabilistic calibration of clinical models."""

def compute_brier_score(y_true, probabilities):
    """Calculates the mean squared difference between predicted probabilities and actual binary outcomes."""
    if len(y_true) == 0:
        return 0.0
    total_sq_err = sum((p - y) ** 2 for y, p in zip(y_true, probabilities))
    return total_sq_err / len(y_true)
