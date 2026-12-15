import pytest
import calc

from hypothesis import given, example, strategies as st


# P1: Output set
@given(score=st.floats(min_value=0, max_value=100))
def test_letter_grade_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# P2: Error contract
@given(score=st.one_of(
    st.integers(-100, -1),
    st.integers(101, 200)
))
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# P3: Range invariant
@given(scores=st.lists(
    st.integers(0, 100),
    min_size=1,
    max_size=30
))
def test_gpa_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# P4: Metamorphic property
@given(scores=st.lists(
    st.integers(0, 100),
    min_size=1,
    max_size=30
))
def test_gpa_order_independence(scores):
    assert calc.gpa(scores) == pytest.approx(
        calc.gpa(list(reversed(scores)))
    )


# P5: Monotonicity
@given(
    a=st.integers(0, 100),
    b=st.integers(0, 100)
)
def test_letter_grade_monotonic(a, b):
    rank = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
    low, high = sorted((a, b))
    assert rank[calc.letter_grade(low)] <= rank[
        calc.letter_grade(high)
    ]


# P6: Scholarship output set
@given(
    gpa_val=st.floats(0, 4),
    credits=st.integers(0, 40),
    has_violation=st.booleans()
)
def test_scholarship_valid_set(gpa_val, credits, has_violation):
    result = calc.scholarship(gpa_val, credits, has_violation)
    assert result in {0, 50, 70, 100}


# P7: Violation invariant
@given(
    gpa_val=st.floats(0, 4),
    credits=st.integers(0, 40)
)
def test_scholarship_violation(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# P8: Total score range
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_range(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


# P9: Total score error contract for every field
LIMITS = {
    "att": 10,
    "lab": 40,
    "quiz1": 10,
    "quiz2": 10,
    "exam": 30,
}


CASES = [
    pytest.param(field, side)
    for field in LIMITS
    for side in ("below", "above")
    if (field, side) != ("lab", "above")
]


@pytest.mark.parametrize("field,side", CASES)
@given(data=st.data())
def test_total_score_invalid_field(field, side, data):
    values = {
        name: data.draw(st.integers(0, maximum))
        for name, maximum in LIMITS.items()
        if name != field
    }

    if side == "below":
        values[field] = data.draw(st.integers(-5, -1))
    else:
        values[field] = data.draw(
            st.integers(LIMITS[field] + 1, 60)
        )

    with pytest.raises(ValueError):
        calc.total_score(**values)


# Known implementation bug discovered in B1
@pytest.mark.xfail(
    strict=True,
    reason="lab=41 is accepted despite the specified 0-40 range"
)
@given(
    att=st.integers(0, 10),
    lab=st.integers(41, 60),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
@example(att=0, lab=41, quiz1=0, quiz2=0, exam=0)
def test_total_score_lab_above(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)
