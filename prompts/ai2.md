# AI 2 — Google Gemini

- AI: Google Gemini
- Model: Auto (confirmed via Response details; exact model version not disclosed)
- Date: 2026-12-15

## Prompt 1 — Initial test generation

Generate pytest unit tests for the supplied calc.py module
using its specification as the oracle.

Requirements:
- Test all four public functions.
- Include normal, boundary and invalid inputs.
- Verify expected return values and ValueError contracts.
- Identify discrepancies between implementation and specification.
- Do not modify calc.py.
- Do not initially mark failing tests as xfail.
- Return executable Python pytest code.

## Follow-up messages

The AI requested the source code and specification.
The user sent "cat calc.py", after which the AI requested
the actual contents of the file.
The full calc.py source code was then supplied.

## Experiment conditions

Previous Pynguin, Hypothesis and ChatGPT test results
were not supplied to Gemini.

## Input source code

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam

```

## Prompt 2 — Coverage-guided iteration

The generated pytest suite has been executed.

Initial results:
- Total tests: 75
- Passed: 73
- Failed: 2
- Line coverage: 100% (39/39)
- Branch coverage: 100% (30/30)
- Missing lines and branches: none.

Failed tests:
test_total_score_invalid_inputs_raise_value_error[5-41-5-5-15]

test_total_score_invalid_inputs_raise_value_error[10-50-10-10-30]

Both failed at line 206 with:
DID NOT RAISE ValueError

Requirements:
1. Classify the failures as AI hallucination or implementation bugs using the specification.
2. Preserve confirmed implementation bugs using pytest.mark.xfail(strict=True).
3. Mark only the failing parameterized cases, not the entire test function.
4. Improve boundary and business-rule testing even though coverage is already 100%.
5. Preserve all existing valid tests.
6. Do not modify calc.py.
7. Return the complete updated pytest file.

## Manual validation and correction

The second AI response generated 81 tests.

Execution results:
- 78 passed
- 1 failed
- 2 xfailed

The failed scholarship test expected 50 for
GPA=3.79 and credits=15.

According to the specification, the correct
expected value is 70.

The expected value was manually corrected.
The production source code was not modified.

Final results:
- 79 passed
- 2 xfailed
- Line coverage: 100%
- Branch coverage: 100%
