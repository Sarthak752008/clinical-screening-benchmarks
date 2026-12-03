"""Matthews Correlation Coefficient (MCC) for imbalanced binary screening evaluation."""

import math


def compute_mcc(tp, tn, fp, fn):
    """Computes Matthews Correlation Coefficient in [-1.0, 1.0]."""
    denom = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    if denom == 0.0:
        return 0.0
    return ((tp * tn) - (fp * fn)) / denom
