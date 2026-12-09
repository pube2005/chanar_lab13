#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_0)


def test_1():
    var_63 = calc_.gpa(scores=(False, 2, 86.17))
    assert var_63 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_71 = calc_.scholarship(gpa_val=True, credits=var_63, has_violation=set())
    assert var_71 == 0


def test_2():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0


def test_3():
    var_43 = calc_.letter_grade(score=1)
    assert var_43 == "F"


def test_4():
    var_63 = calc_.gpa(scores=(False,))
    assert var_63 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_71 = calc_.scholarship(gpa_val=True, credits=var_63, has_violation=set())
    assert var_71 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"L\x18\xe5>\x91\xc5<@")


def test_6():
    var_63 = calc_.gpa(scores=(False,))
    assert var_63 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_92 = calc_.total_score(
        att=var_63, lab=var_63, quiz1=var_63, quiz2=var_63, exam=var_63
    )
    assert var_92 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(60, -1563, "7l4;x\t"))


def test_8():
    var_63 = calc_.gpa(scores=(False,))
    assert var_63 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_71 = calc_.scholarship(gpa_val=True, credits=var_63, has_violation=set())
    assert var_71 == 0
    var_82 = False
    var_89 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=141, credits=var_89, has_violation=var_82)


def test_9():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    var_56 = lambda *args, **kwargs: ['H"m3pWi', True, 'FX=t`#"q$f(U\\R#np\ng']
    var_57 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_56)
    assert var_57 == 0
    var_58 = calc_.letter_grade
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1896.18, lab=True, quiz1=b"\x01", quiz2=var_0, exam=var_58
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-903, credits="NIcif)", has_violation=tuple)


@pytest.mark.xfail(strict=True)
def test_11():
    var_33 = calc_.letter_grade(score=90)
    assert var_33 == "A"
    var_28 = calc_.letter_grade
    calc_.total_score(
        att=False,
        lab=b".\xe5B\x81\x18\xcd0\xba",
        quiz1=(var_28, var_33),
        quiz2=var_28,
        exam='CC\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\nCA',
    )


def test_12():
    var_56 = calc_.gpa
    var_59 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.total_score(att=566, lab=var_56, quiz1=var_59, quiz2=var_56, exam=var_59)


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3.4, credits=-2151, has_violation=[])


def test_14():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation={})
    assert var_0 == 50


def test_15():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    var_56 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=None)
    assert var_56 == 0


def test_16():
    var_63 = calc_.gpa(scores=(False,))
    assert var_63 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_71 = calc_.scholarship(gpa_val=True, credits=var_63, has_violation=set())
    assert var_71 == 0
    var_79 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_63,
            lab=220,
            quiz1={var_63, var_79},
            quiz2=var_71,
            exam=calc_.total_score,
        )


def test_17():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    var_57 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_0, quiz1=var_0, quiz2=var_57, exam=785)


def test_18():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    var_57 = True
    var_66 = complex
    with pytest.raises(ValueError):
        calc_.total_score(att=var_57, lab=var_57, quiz1=-2030, quiz2=[], exam=var_66)


def test_19():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    var_57 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_57, quiz1=False, quiz2=2962.08, exam="1m/HnqQ#tGzY#K4n["
        )


def test_20():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=-2364.36,
            quiz1=lambda *args, **kwargs: False,
            quiz2=calc_.gpa,
            exam="INBq,j=#P% t^A",
        )


def test_21():
    var_63 = calc_.gpa(scores=(False,))
    assert var_63 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_63, lab=var_63, quiz1=1157.94, quiz2=3, exam=True)


def test_22():
    var_0 = calc_.scholarship(gpa_val=4, credits=1239.49, has_violation=3.0)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=False, quiz2=-1, exam=[var_0, -967.09]
        )


def test_23():
    var_63 = calc_.gpa(scores=(False,))
    assert var_63 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_71 = -537
    var_82 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_82, quiz1=var_63, quiz2=var_82, exam=var_71)
