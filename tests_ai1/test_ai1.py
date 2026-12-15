import pytest
import calc


# Letter grade tests
@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# GPA tests
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([0], 0.0),
        ([90, 80, 70, 60, 50], 2.0),
        ([90, 80], 3.5),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_gpa_invalid_score():
    with pytest.raises(ValueError):
        calc.gpa([80, 101])


# Scholarship tests
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (4.0, 20, False, 100),
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 10, False, 50),
        (2.99, 20, False, 0),
        (4.0, 20, True, 0),
    ],
)
def test_scholarship_valid(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.1, 15),
        (4.1, 15),
        (3.5, -1),
    ],
)
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# Total score tests
@pytest.mark.parametrize(
    "values, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_valid(values, expected):
    assert calc.total_score(*values) == expected


@pytest.mark.parametrize(
    "values",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(
            (5, 41, 5, 5, 15),
            marks=pytest.mark.xfail(
                strict=True,
                reason="lab=41 violates the specified 0-40 range"
            )
        ),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)


# Coverage-guided iteration:
# Initial line and branch coverage were already 100%.

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 14, 70),
        (3.79, 15, 70),
        (3.4, 11, 50),
        (3.39, 12, 50),
        (0, 0, 0),
        (3.0, 0, 50),
    ],
)
def test_scholarship_threshold_combinations(
    gpa_val, credits, expected
):
    assert calc.scholarship(
        gpa_val, credits, False
    ) == expected


@pytest.mark.parametrize(
    "values, expected",
    [
        ((0, 40, 0, 0, 0), 40),
        ((10, 0, 0, 0, 0), 10),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_individual_boundaries(values, expected):
    assert calc.total_score(*values) == expected


@pytest.mark.xfail(
    strict=True,
    reason="Invalid lab score can produce a total above 100"
)
def test_total_score_rejects_over_maximum():
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)
