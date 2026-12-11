import pytest

from problem_05 import Duration


def test_정수로_나누기():
    r = Duration(1500) / 5
    assert isinstance(r, Duration), f"기록 / 정수 는 Duration 이어야 합니다: {r!r}"
    assert r.seconds == 300


def test_초_이하는_버린다():
    r = Duration(1500) / 7
    assert isinstance(r, Duration) and r.seconds == 214
    assert str(r) == "3:34"


def test_0으로_나누기():
    with pytest.raises(ZeroDivisionError):
        Duration(1500) / 0


def test_기록으로_나누기():
    r = Duration(600) / Duration(1200)
    assert isinstance(r, float), f"기록 / 기록 은 float 여야 합니다: {r!r}"
    assert r == 0.5
    assert Duration(1500) / Duration(1200) == 1.25


def test_0초_기록으로_나누기():
    with pytest.raises(ZeroDivisionError):
        Duration(10) / Duration(0)


def test_원래_기록은_그대로():
    d = Duration(1500)
    d / 5
    d / Duration(300)
    assert d.seconds == 1500


def test_모르는_타입():
    d = Duration(1500)
    with pytest.raises(TypeError):
        d / 2.5
    with pytest.raises(TypeError):
        d / "5"
    assert d.__truediv__(2.5) is NotImplemented
