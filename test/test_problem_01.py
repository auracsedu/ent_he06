import pytest

from problem_01 import Duration


def test_seconds_속성():
    assert Duration(125).seconds == 125
    assert Duration(0).seconds == 0


@pytest.mark.parametrize(
    "sec, s",
    [(125, "2:05"), (59, "0:59"), (0, "0:00"), (60, "1:00"), (600, "10:00"), (3599, "59:59"),
     (3600, "1:00:00"), (3723, "1:02:03"), (36000, "10:00:00"), (7265, "2:01:05")],
)
def test_str(sec, s):
    assert str(Duration(sec)) == s, f"str(Duration({sec}))이 {str(Duration(sec))!r}, 기대값 {s!r}"


@pytest.mark.parametrize("sec", [0, 5, 125, 3723])
def test_repr(sec):
    assert repr(Duration(sec)) == f"Duration({sec})"


def test_둘_다_문자열을_돌려준다():
    d = Duration(125)
    assert isinstance(d.__str__(), str), "__str__은 문자열을 return 해야 합니다 (print가 아닙니다)"
    assert isinstance(d.__repr__(), str), "__repr__은 문자열을 return 해야 합니다"


def test_print와_f문자열은_str을_쓴다(capsys):
    d = Duration(125)
    print(d)
    assert capsys.readouterr().out == "2:05\n"
    assert f"기록: {d}" == "기록: 2:05"


def test_리스트_안에서는_repr을_쓴다():
    assert str([Duration(5), Duration(70)]) == "[Duration(5), Duration(70)]"


def test_repr을_그대로_실행하면_같은_기록():
    d = Duration(3723)
    assert eval(repr(d)).seconds == 3723


@pytest.mark.parametrize("bad", [-1, -100, 2.5, "125", None])
def test_잘못된_값은_ValueError(bad):
    with pytest.raises(ValueError):
        Duration(bad)
