def is_valid_score(score: int) -> bool:
    return 0 <= score <= 100
def grade_label(score: int) -> str:
    if not is_valid_score(score):
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    return "F"