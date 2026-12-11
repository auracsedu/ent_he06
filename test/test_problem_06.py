import pytest

from problem_06 import Duration, Lap


def test_속성():
    lap = Lap(3, 95)
    assert lap.number == 3
    assert lap.seconds == 95


def test_str과_repr():
    assert str(Lap(3, 95)) == "3바퀴 1:35"
    assert str(Lap(12, 3723)) == "12바퀴 1:02:03"
    assert repr(Lap(3, 95)) == "Lap(3, 95)"
    assert str([Lap(1, 9)]) == "[Lap(1, 9)]"


def test_기록이기도_하다():
    lap = Lap(3, 95)
    assert isinstance(lap, Lap)
    assert isinstance(lap, Duration), "class Lap(Duration): 으로 상속받으세요"


def test_검사도_물려받는다():
    with pytest.raises(ValueError):
        Lap(1, -5)
    with pytest.raises(ValueError):
        Lap(1, 2.5)


def test_비교와_정렬을_물려받는다():
    laps = [Lap(1, 98), Lap(2, 95), Lap(3, 101)]
    assert min(laps).number == 2
    assert [l.number for l in sorted(laps)] == [2, 1, 3]
    assert Lap(1, 60) == Duration(60)
    assert Lap(1, 60) < Duration(61)


def test_계산을_물려받는다():
    laps = [Lap(1, 98), Lap(2, 95), Lap(3, 101)]
    total = sum(laps)
    assert type(total) is Duration and total.seconds == 294
    r = Lap(1, 98) + Lap(2, 95)
    assert type(r) is Duration and r.seconds == 193, "물려받은 __add__ 는 Duration 을 만듭니다"
    assert (Lap(1, 300) / 5).seconds == 60


def test_super_init을_쓴다():
    import inspect

    src = inspect.getsource(Lap.__init__)
    assert "super().__init__" in src, "부모의 __init__ 을 super().__init__(seconds) 로 부르세요"


def test_str은_부모의_str을_쓴다():
    import inspect

    src = inspect.getsource(Lap.__str__)
    assert "super().__str__()" in src or "Duration.__str__(self)" in src, "뒷부분은 super().__str__() 로 받으세요"


@pytest.mark.parametrize("name", ["__eq__", "__lt__", "__le__", "__add__", "__radd__", "__truediv__", "__bool__"])
def test_물려받은_메서드는_다시_쓰지_않는다(name):
    assert name not in Lap.__dict__, f"{name} 은 Duration 에 있으니 Lap 에 다시 쓰지 않습니다"
