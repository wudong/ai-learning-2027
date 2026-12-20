def average(scores: list[int]) -> float:
    """Return the average of a list of scores."""
    t = 0
    for x in scores:
        t = t + x
    return round(t / len(scores), 1)


def letter_grade(avg: float) -> str:
    """Return "A+" for 97 and over, "A" for 90 and over, "B" for 80 and over, else "C"."""
    if avg >= 97:
        return "A+"
    elif avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    else:
        return "C"


def report(name: str, scores: list[int]) -> None:
    """Print the name, the average and the letter grade."""
    print(name, average(scores), letter_grade(average(scores)))


report("Mia", [88, 92, 79])
report("Zoe", [95, 98, 91])
report("Leo", [70, 85, 81]) 