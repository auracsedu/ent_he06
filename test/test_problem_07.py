import pytest

from problem_07 import Duration, Lap, RunLog


def make():
    log = RunLog()
    log.add(Duration(300))
    log.add(Lap(2, 95))
    log.add(Duration(280))
    return log


def test_빈_기록장():
    log = RunLog()
    assert len(log) == 0
    assert log.records == []
    assert log.best() is None
    t = log.total()
    assert isinstance(t, Duration) and t.seconds == 0
    assert list(log) == []


def test_기록장마다_따로():
    a = RunLog()
    a.add(Duration(1))
    assert len(RunLog()) == 0, "records = [] 는 __init__ 안에서 self.records 로 만드세요"


def test_add는_돌려주는_값이_없다():
    assert RunLog().add(Duration(1)) is None


def test_len():
    assert len(make()) == 3


def test_인덱스():
    log = make()
    assert log[0].seconds == 300
    assert isinstance(log[1], Lap)
    assert log[-1].seconds == 280
    with pytest.raises(IndexError):
        log[3]


def test_in():
    log = make()
    assert Duration(95) in log
    assert Duration(300) in log
    assert Duration(1) not in log


def test_for():
    assert [str(r) for r in make()] == ["5:00", "2바퀴 1:35", "4:40"]


def test_for로_되는_것들():
    log = make()
    assert [r.seconds for r in sorted(log)] == [95, 280, 300]
    s = sum(log)
    assert isinstance(s, Duration) and s.seconds == 675
    assert max(log).seconds == 300
    assert len(list(log)) == 3


def test_repr():
    assert repr(make()) == "RunLog([Duration(300), Lap(2, 95), Duration(280)])"
    assert repr(RunLog()) == "RunLog([])"


def test_best와_total():
    log = make()
    assert log.best() is log[1]
    t = log.total()
    assert isinstance(t, Duration) and t.seconds == 675


def test_best는_같으면_먼저_넣은_것():
    log = RunLog()
    a, b = Duration(90), Lap(1, 90)
    log.add(a)
    log.add(b)
    assert log.best() is a


@pytest.mark.parametrize("name", ["__len__", "__getitem__", "__contains__", "__iter__"])
def test_매직_메서드를_직접_만든다(name):
    assert name in RunLog.__dict__, f"RunLog 에 {name} 을 만드세요"
