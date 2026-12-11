import pytest

from problem_02 import Duration


@pytest.mark.parametrize("a, b, expected", [(300, 300, True), (300, 301, False), (0, 0, True)])
def test_같은지(a, b, expected):
    result = Duration(a) == Duration(b)
    assert result is expected, f"Duration({a}) == Duration({b}) 가 {result!r}, 기대값 {expected}"
    result = Duration(a) != Duration(b)
    assert result is (not expected), "!= 는 __eq__ 의 결과를 뒤집어 계산됩니다"


def test_다른_타입과는_False():
    d = Duration(300)
    assert (d == 300) is False, "기록과 정수는 다른 것으로 봅니다"
    assert (300 == d) is False
    assert (d == "5:00") is False
    assert (d == None) is False
    assert (d != 300) is True


def test_모르는_타입에는_NotImplemented를_돌려준다():
    d = Duration(300)
    assert d.__eq__(300) is NotImplemented, "모르는 타입이면 False 가 아니라 NotImplemented 를 return 하세요"
    assert d.__lt__(300) is NotImplemented
    assert d.__le__(300) is NotImplemented


@pytest.mark.parametrize(
    "a, b, lt, le",
    [(300, 301, True, True), (300, 300, False, True), (301, 300, False, False), (0, 1, True, True)],
)
def test_크기_비교(a, b, lt, le):
    x, y = Duration(a), Duration(b)
    assert (x < y) is lt, f"Duration({a}) < Duration({b}) 는 {lt}"
    assert (x <= y) is le, f"Duration({a}) <= Duration({b}) 는 {le}"
    assert (x > y) is (not le), "> 는 __lt__ 를 뒤집어 부릅니다"
    assert (x >= y) is (not lt), ">= 는 __le__ 를 뒤집어 부릅니다"


def test_정수와는_크기_비교가_안_된다():
    with pytest.raises(TypeError):
        Duration(300) < 300
    with pytest.raises(TypeError):
        Duration(300) <= 300


def test_정렬과_최솟값():
    rs = [Duration(310), Duration(295), Duration(330)]
    assert [r.seconds for r in sorted(rs)] == [295, 310, 330]
    assert min(rs).seconds == 295
    assert max(rs).seconds == 330
    assert [r.seconds for r in rs] == [310, 295, 330], "sorted 는 원래 리스트를 바꾸지 않습니다"


def test_in도_eq를_쓴다():
    rs = [Duration(310), Duration(295)]
    assert Duration(295) in rs
    assert Duration(1) not in rs
    assert rs.index(Duration(295)) == 1
