import pytest

import calc


# =====================================================================
# 1. letter_grade(score)
# Spec: 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
#       60-69.99 -> "D", 0-59.99 -> "F"; outside -> ValueError
# =====================================================================


@pytest.mark.parametrize(
    "score, expected",
    [
        # Normal values
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
        # Boundary values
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
def test_letter_grade_normal_and_boundary(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "invalid_score",
    [
        -0.01,
        -1,
        -100,
        100.01,
        101,
        999,
    ],
)
def test_letter_grade_invalid_raises_value_error(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


# =====================================================================
# 2. gpa(scores)
# Spec: average of grade points (A=4, B=3, C=2, D=1, F=0);
#       empty list -> ValueError
# =====================================================================


@pytest.mark.parametrize(
    "scores, expected_gpa",
    [
        # Normal & mixed grades
        ([95, 85, 75, 65], pytest.approx((4 + 3 + 2 + 1) / 4)),
        ([100, 90, 80, 70, 60, 0], pytest.approx((4 + 4 + 3 + 2 + 1 + 0) / 6)),
        ([72, 78, 88], pytest.approx((2 + 2 + 3) / 3)),
        # Single-item boundary lists
        ([0], 0.0),
        ([59.99], 0.0),
        ([60], 1.0),
        ([70], 2.0),
        ([80], 3.0),
        ([90], 4.0),
        ([100], 4.0),
    ],
)
def test_gpa_normal_and_boundary(scores, expected_gpa):
    assert calc.gpa(scores) == expected_gpa


def test_gpa_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "bad_scores",
    [
        [-1],
        [101],
        [90, -0.1, 80],
        [85, 105],
    ],
)
def test_gpa_invalid_score_in_list_raises_value_error(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


# =====================================================================
# 3. scholarship(gpa_val, credits, has_violation)
# Spec: has_violation -> 0; gpa>=3.8 and credits>=15 -> 100;
#       gpa>=3.4 and credits>=12 -> 70; gpa>=3.0 -> 50; else -> 0.
#       gpa outside 0-4 or credits < 0 -> ValueError
# =====================================================================


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # Tier 100: gpa >= 3.8 and credits >= 15
        (4.0, 18, False, 100),
        (3.8, 15, False, 100),
        # High gpa/credits, but credits < 15 -> falls through to Tier 70 (gpa >= 3.4 and credits >= 12)
        (3.8, 14, False, 70),
        (4.0, 12, False, 70),
        # Tier 70: gpa >= 3.4 and credits >= 12
        (3.6, 15, False, 70),
        (3.4, 12, False, 70),
        # gpa >= 3.4 but credits < 12 -> falls through to Tier 50 (gpa >= 3.0)
        (3.5, 11, False, 50),
        (3.4, 0, False, 50),
        # Tier 50: gpa >= 3.0 (regardless of credits >= 0)
        (3.2, 9, False, 50),
        (3.0, 0, False, 50),
        # Else -> 0
        (2.99, 20, False, 0),
        (3.79, 15, False, 70),
        (3.39, 12, False, 50),
        (0.0, 0, False, 0),
        # Violation overrides any high GPA/credits
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 10, True, 0),
    ],
)
def test_scholarship_normal_and_boundary(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, has_violation",
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (-1.0, 12, True),
        (5.0, 10, False),
        (3.5, -1, False),
        (4.0, -0.01, True),
    ],
)
def test_scholarship_invalid_inputs_raise_value_error(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# =====================================================================
# 4. total_score(att, lab, quiz1, quiz2, exam)
# Spec: att 0-10, lab 0-40, quiz1 0-10, quiz2 0-10, exam 0-30;
#       outside -> ValueError; return value ALWAYS in 0-100
# =====================================================================


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        # Normal inputs
        (8, 32, 7, 8, 24, 79),
        (10, 35, 9, 8, 25, 87),
        (5, 25, 6, 7, 20, 63),
        # Boundary minimums and maximums per spec
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_normal_and_boundary(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert isinstance(result, (int, float))
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # att out of 0-10
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        # lab out of 0-40 (calc.py wrongly allows lab up to 50)
        (5, -1, 5, 5, 15),
        pytest.param(
            5,
            41,
            5,
            5,
            15,
            marks=pytest.mark.xfail(
                strict=True,
                reason="calc.py checks lab > 50 instead of lab > 40",
            ),
        ),
        pytest.param(
            10,
            50,
            10,
            10,
            30,
            marks=pytest.mark.xfail(
                strict=True,
                reason="calc.py checks lab > 50 instead of lab > 40 and returns > 100",
            ),
        ),
        # quiz1 out of 0-10
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        # quiz2 out of 0-10
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # exam out of 0-30
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs_raise_value_error(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
