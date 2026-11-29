from src.brier_score import compute_brier_score

def test_perfect_calibration_brier_score():
    y_true = [1, 0, 1, 0]
    probs = [1.0, 0.0, 1.0, 0.0]
    assert compute_brier_score(y_true, probs) == 0.0

def test_worst_case_brier_score():
    y_true = [1, 0]
    probs = [0.0, 1.0]
    assert compute_brier_score(y_true, probs) == 1.0

def test_random_guess_brier_score():
    y_true = [1, 0, 1, 0]
    probs = [0.5, 0.5, 0.5, 0.5]
    assert compute_brier_score(y_true, probs) == 0.25
