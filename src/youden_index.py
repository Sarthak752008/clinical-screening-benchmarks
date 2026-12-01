"""Youden's J statistic calculation for optimal clinical screening threshold selection."""


def compute_youden_j(sensitivity, specificity):
    """Computes Youden's J statistic (J = sensitivity + specificity - 1)."""
    return sensitivity + specificity - 1.0


def find_optimal_threshold(y_true, scores, thresholds=None):
    """Finds the decision threshold that maximizes Youden's J statistic."""
    if not y_true or len(y_true) != len(scores):
        return 0.5, 0.0
    if thresholds is None:
        thresholds = sorted(set(scores), reverse=True)

    pos = sum(1 for y in y_true if y == 1)
    neg = sum(1 for y in y_true if y == 0)
    if pos == 0 or neg == 0:
        return 0.5, 0.0

    best_thresh = 0.5
    best_j = -1.0
    for t in thresholds:
        tp = sum(1 for y, s in zip(y_true, scores) if y == 1 and s >= t)
        tn = sum(1 for y, s in zip(y_true, scores) if y == 0 and s < t)
        j = compute_youden_j(tp / pos, tn / neg)
        if j > best_j:
            best_j = j
            best_thresh = t
    return best_thresh, best_j
