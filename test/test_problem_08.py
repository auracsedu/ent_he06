import pytest

from problem_08 import Duration, Goal, Lap, RunLog


def test_처음_상태():
    g = Goal(Duration(300))
    assert g.target == Duration(300)
    assert g.checked == 0
    assert g.passed == 0
    assert g.rate() == 0.0


def test_부르기():
    g = Goal(Duration(300))
    assert g(Duration(290)) is True
    assert g(Duration(300)) is True, "목표와 같아도 통과입니다"
    assert g(Lap(3, 320)) is False


def test_세기():
    g = Goal(Duration(300))
    g(Duration(290))
    g(Duration(300))
    g(Lap(3, 320))
    assert (g.checked, g.passed) == (3, 2)
    assert g.rate() == pytest.approx(2 / 3)


def test_목표마다_따로_센다():
    a = Goal(Duration(300))
    b = Goal(Duration(100))
    a(Duration(10))
    assert (b.checked, b.passed) == (0, 0)


def test_filter에_넘기기():
    log = RunLog()
    for s in [310, 295, 300, 330]:
        log.add(Duration(s))
    g = Goal(Duration(300))
    assert [r.seconds for r in filter(g, log)] == [295, 300]
    assert (g.checked, g.passed) == (4, 2)


def test_map과_any():
    log = RunLog()
    for s in [310, 295]:
        log.add(Duration(s))
    assert any(map(Goal(Duration(200)), log)) is False
    assert all(map(Goal(Duration(400)), log)) is True


def test_repr():
    assert repr(Goal(Duration(300))) == "Goal(Duration(300))"


def test_call을_만든다():
    assert "__call__" in Goal.__dict__, "Goal 에 __call__ 을 만드세요"
