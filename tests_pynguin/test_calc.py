#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_67 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=set())
    assert var_67 == 50
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_1():
    var_0 = calc_.gpa(scores=b"\x1a")
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_2():
    var_4 = calc_.letter_grade(score=True)
    assert var_4 == "F"


def test_3():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-4314)


def test_4():
    var_0 = calc_.scholarship(gpa_val=True, credits=211, has_violation=())
    assert var_0 == 0


def test_5():
    var_1 = dict
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=183.15, credits=set, has_violation=var_1)


def test_6():
    var_53 = calc_.gpa(scores=(3.4, False))
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_54 = calc_.total_score(
        att=var_53, lab=var_53, quiz1=var_53, quiz2=var_53, exam=True
    )
    assert var_54 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xe8\x10?T\xd68g1\xc7\x18")


def test_8():
    var_53 = calc_.gpa(scores=(3.4, False))
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_54 = calc_.total_score(
        att=var_53, lab=var_53, quiz1=var_53, quiz2=var_53, exam=True
    )
    assert var_54 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_53, credits=-370.46, has_violation=var_53)


def test_9():
    var_13 = -1585.34
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_13, credits=var_13, has_violation=var_13)


def test_10():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1,
            lab=complex(-4946.4256, 1151.79),
            quiz1=-2218,
            quiz2=b"x\xb3\xa8\xf7",
            exam=complex,
        )


def test_11():
    var_48 = lambda *args, **kwargs: 1
    with pytest.raises(ValueError):
        calc_.total_score(
            att=218,
            lab=4667,
            quiz1=[">8&9qRM", -245.07],
            quiz2=b"t&\x13\x85\xb8\xcc\xcc\xda\xe3\xf1\x85\xd7>\xb7",
            exam=var_48,
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=5552,
            quiz1=[-104],
            quiz2=False,
            exam=lambda *args, **kwargs: ":B",
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"V\x0c\xc1\x08\x12\xe7\x1b\xd4\xd3\x81f\xcbk\x94\xad\xff")


def test_14():
    var_67 = calc_.scholarship(gpa_val=2, credits=True, has_violation={})
    assert var_67 == 0
    var_72 = calc_.total_score(
        att=var_67, lab=var_67, quiz1=var_67, quiz2=var_67, exam=var_67
    )
    assert var_72 == 0
    var_74 = calc_.letter_grade(score=70)
    assert var_74 == "C"


def test_15():
    var_0 = calc_.scholarship(
        gpa_val=False, credits=True, has_violation={-971.35, 1394.77}
    )
    assert var_0 == 0


def test_16():
    var_53 = calc_.gpa(scores=(3.4, False))
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_54 = calc_.total_score(
        att=var_53, lab=var_53, quiz1=var_53, quiz2=var_53, exam=True
    )
    assert var_54 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_54,
            lab=-1420.88,
            quiz1=None,
            quiz2={"Ирц 0-10 хооронд": False},
            exam=var_54,
        )


def test_17():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=7.66, quiz1=-1553.52, quiz2=(), exam="c")


def test_18():
    var_0 = calc_.scholarship(gpa_val=True, credits=211, has_violation=())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=864.12,
            quiz2=complex(3271.55, -1536.7),
            exam=var_0,
        )


def test_19():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"b\x8c\x01\x85~j\x8e")


def test_20():
    var_53 = calc_.gpa(scores=(3.4, False))
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_53, lab=var_53, quiz1=var_53, quiz2=949.04, exam=var_53
        )


def test_21():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[60.0, 912.0])


def test_22():
    var_53 = calc_.gpa(scores=(3.4, False))
    assert var_53 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_54 = calc_.total_score(
        att=var_53, lab=var_53, quiz1=var_53, quiz2=var_53, exam=True
    )
    assert var_54 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_71 = lambda *args, **kwargs: "Шалгалт 0-30 хооронд B"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_54, lab=var_53, quiz1=var_53, quiz2=-1310, exam=var_71
        )


def test_23():
    var_67 = calc_.scholarship(gpa_val=2, credits=True, has_violation={})
    assert var_67 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_67, lab=var_67, quiz1=var_67, quiz2=var_67, exam=3146)


def test_24():
    var_67 = calc_.scholarship(gpa_val=2, credits=True, has_violation={})
    assert var_67 == 0
    var_72 = calc_.total_score(
        att=var_67, lab=var_67, quiz1=var_67, quiz2=var_67, exam=var_67
    )
    assert var_72 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_72, lab=var_72, quiz1=False, quiz2=var_72, exam=-1585.30000000001
        )


def test_25():
    var_67 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=set())
    assert var_67 == 50
