from lab_module.validator import grade_label, is_valid_score


def test_valid_scores():
    assert is_valid_score(0)
    assert is_valid_score(75)
    assert is_valid_score(100)


def test_invalid_scores():
    assert not is_valid_score(-1)
    assert not is_valid_score(101)


def test_grade_label():
    assert grade_label(95) == "A"
    assert grade_label(85) == "B"
    assert grade_label(75) == "C"
    assert grade_label(60) == "F"