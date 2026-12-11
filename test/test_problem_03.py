import pytest

from problem_03 import Duration


def sec(d):
    assert isinstance(d, Duration), f"결과가 Duration 이 아닙니다: {d!r}"
    return d.seconds


def test_더하기():
    assert sec(Duration(300) + Duration(125)) == 425
    assert sec(Duration(0) + Duration(0)) == 0


def test_빼기():
    assert sec(Duration(300) - Duration(125)) == 175
    assert sec(Duration(300) - Duration(300)) == 0


def test_더_긴_기록을_빼면_ValueError():
    with pytest.raises(ValueError):
        Duration(125) - Duration(300)


def test_곱하기():
    assert sec(Duration(300) * 3) == 900
    assert sec(Duration(300) * 0) == 0


def test_정수가_왼쪽에_있는_곱하기():
    assert sec(3 * Duration(300)) == 900, "3 * d 는 d.__rmul__(3) 이 처리합니다"


def test_원래_기록은_그대로():
    a, b = Duration(300), Duration(125)
    a + b
    a - b
    a * 3
    3 * a
    assert a.seconds == 300 and b.seconds == 125, "계산은 새 Duration 을 돌려주고 원래 것은 바꾸지 않습니다"


def test_새_객체를_돌려준다():
    a = Duration(300)
    assert (a * 1) is not a
    assert (a + Duration(0)) is not a


def test_결과로_이어서_계산():
    a, b = Duration(300), Duration(125)
    assert str(a + b) == "7:05"
    assert (a + b) * 2 == Duration(850)
    assert sec(a + b - Duration(25)) == 400


def test_모르는_타입은_TypeError():
    d = Duration(300)
    with pytest.raises(TypeError):
        d + 60
    with pytest.raises(TypeError):
        d - 60
    with pytest.raises(TypeError):
        d * 1.5
    with pytest.raises(TypeError):
        1.5 * d
    with pytest.raises(TypeError):
        d * d


def test_모르는_타입에는_NotImplemented를_돌려준다():
    d = Duration(300)
    assert d.__add__(60) is NotImplemented, "raise 가 아니라 return NotImplemented 입니다"
    assert d.__mul__(1.5) is NotImplemented
