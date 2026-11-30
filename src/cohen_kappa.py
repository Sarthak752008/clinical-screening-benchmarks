"""Cohen's Kappa statistic calculation for inter-rater and model-clinician diagnostic agreement."""

def compute_cohens_kappa(rater1_preds, rater2_preds, num_classes=2):
    """Calculates Cohen's Kappa coefficient between two sets of categorical predictions."""
    if len(rater1_preds) != len(rater2_preds) or len(rater1_preds) == 0:
        return 0.0
    n = len(rater1_preds)
    # Observed agreement
    po = sum(1 for a, b in zip(rater1_preds, rater2_preds) if a == b) / n
    # Expected agreement
    pe = 0.0
    for c in range(num_classes):
        p1 = sum(1 for a in rater1_preds if a == c) / n
        p2 = sum(1 for b in rater2_preds if b == c) / n
        pe += p1 * p2
    if pe == 1.0:
        return 1.0
    return (po - pe) / (1.0 - pe)
