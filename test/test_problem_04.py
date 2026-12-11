import pytest

from problem_04 import Duration


def test_sum():
    laps = [Duration(95), Duration(102), Duration(99)]
    total = sum(laps)
    assert isinstance(total, Duration), f"sum 결과가 Duration 이 아닙니다: {total!r}"
    assert total.seconds == 296
    assert str(total) == "4:56"


def test_하나짜리_sum():
    total = sum([Duration(42)])
    assert isinstance(total, Duration) and total.seconds == 42


def test_0_더하기():
    d = Duration(10)
    r = 0 + d
    assert isinstance(r, Duration) and r.seconds == 10


def test_0_더하기는_새_객체():
    d = Duration(10)
    assert (0 + d) is not d, "새 Duration 을 만들어 돌려주세요"


def test_0이_아니면_TypeError():
    with pytest.raises(TypeError):
        5 + Duration(10)
    with pytest.raises(TypeError):
        0.0 + Duration(10)
    assert Duration(10).__radd__(5) is NotImplemented


def test_bool():
    assert bool(Duration(0)) is False
    assert bool(Duration(1)) is True
    assert bool(Duration(3600)) is True


def test_if와_컴프리헨션():
    ran = []
    if Duration(0):
        ran.append("0초")
    if Duration(7):
        ran.append("7초")
    assert ran == ["7초"]
    kept = [d for d in [Duration(0), Duration(7), Duration(0)] if d]
    assert [d.seconds for d in kept] == [7]


def test_not과_or():
    assert not Duration(0)
    r = Duration(0) or Duration(5)
    assert r.seconds == 5
