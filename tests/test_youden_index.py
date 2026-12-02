from src.youden_index import compute_youden_j, find_optimal_threshold


def test_youden_j_bounds():
    assert compute_youden_j(1.0, 1.0) == 1.0
    assert compute_youden_j(0.5, 0.5) == 0.0


def test_find_optimal_threshold_separable():
    y_true = [1, 1, 0, 0]
    scores = [0.92, 0.81, 0.25, 0.14]
    thresh, j = find_optimal_threshold(y_true, scores)
    assert j == 1.0
    assert 0.25 < thresh <= 0.81
