"""
문제 7. 기록장 (컨테이너: __len__, __getitem__, __contains__, __iter__)

기록 여러 개를 담는 기록장 RunLog 를 작성하세요. Duration 과 Lap 은 완성되어
있습니다(문제 6까지의 답). 기록장에는 Duration 도, Lap 도 들어갑니다.

    RunLog()            빈 기록장. 기록들은 리스트 records 에 넣은 순서대로.
    add(record)         기록을 맨 뒤에 넣습니다. 돌려주는 값은 없습니다. (보통 메서드)
    len(log)            __len__         기록 수
    log[i]              __getitem__     i 번째 기록. 음수 i 도 리스트처럼. 없으면 IndexError
    record in log       __contains__    같은(==) 기록이 있으면 True
    for r in log        __iter__        넣은 순서대로 기록을 하나씩
    repr(log)           __repr__        "RunLog([Duration(300), Lap(2, 95)])" 꼴
    best()              가장 짧은 기록. 같으면 먼저 넣은 것. 비어 있으면 None.
    total()             모든 기록의 합 Duration. 비어 있으면 Duration(0).

예시
    log = RunLog()
    len(log)                 -> 0
    log.best()               -> None
    log.total()              -> Duration(0)
    log.add(Duration(300))
    log.add(Lap(2, 95))
    log.add(Duration(280))
    len(log)                 -> 3
    log[0]                   -> Duration(300)
    log[-1]                  -> Duration(280)
    log[3]                   -> IndexError
    Duration(95) in log      -> True          # Lap(2, 95) 와 초가 같으니까
    Duration(1) in log       -> False
    [str(r) for r in log]    -> ["5:00", "2바퀴 1:35", "4:40"]
    log.best()               -> Lap(2, 95)
    log.total()              -> Duration(675)
    sorted(log)              -> [Lap(2, 95), Duration(280), Duration(300)]
    sum(log)                 -> Duration(675)   # for 처럼 돌면서 더합니다
    repr(log)                -> "RunLog([Duration(300), Lap(2, 95), Duration(280)])"

매직 메서드로 생각하는 법
    지난주에 객체를 담는 객체를 만들 때는 size(), get(i) 같은 메서드를 직접 불렀습니다.
    이번에는 이름을 매직 메서드로 바꿔서 리스트를 쓰듯 쓰게 합니다.
        len(log)       -> log.__len__()
        log[i]         -> log.__getitem__(i)
        x in log       -> log.__contains__(x)
        for r in log   -> log.__iter__() 가 돌려주는 반복자로 하나씩
    sorted, sum, min, list(log) 도 전부 for 와 같은 방법으로 원소를 꺼내므로,
    __iter__ 하나를 만들면 저절로 됩니다.

    네 메서드 모두 안에 있는 self.records(리스트)에게 그대로 맡기면 됩니다.
    리스트도 이 매직 메서드들을 갖고 있으니까요.

힌트
    - __iter__ 는 iter(self.records) 를 돌려주면 됩니다.
    - 리스트 안의 원소는 repr 로 보입니다. f"RunLog({self.records!r})" 의 !r 이
      "repr 로 넣어라" 는 뜻입니다.
    - best 와 total 은 min(self), sum(self, Duration(0)) 처럼 자기 자신을 넘길 수
      있습니다. __iter__ 를 만들었으니까요. (sum 의 두 번째 인자는 시작값입니다)
    - 테스트는 네 매직 메서드를 모두 직접 만들었는지도 확인합니다.
"""


from typing import Optional


# ---- 아래 Duration 과 Lap은(는) 완성된 코드입니다. 고치지 마세요. ----
class Duration:
    def __init__(self, seconds: int) -> None:
        if not isinstance(seconds, int) or seconds < 0:
            raise ValueError("기록은 0 이상의 정수(초)여야 합니다")
        self.seconds = seconds

    def __str__(self) -> str:
        h, rest = divmod(self.seconds, 3600)
        m, s = divmod(rest, 60)
        if h == 0:
            return f"{m}:{s:02d}"
        return f"{h}:{m:02d}:{s:02d}"

    def __repr__(self) -> str:
        return f"Duration({self.seconds})"

    def __eq__(self, other) -> bool:
        if isinstance(other, Duration):
            return self.seconds == other.seconds
        return NotImplemented

    def __lt__(self, other) -> bool:
        if isinstance(other, Duration):
            return self.seconds < other.seconds
        return NotImplemented

    def __le__(self, other) -> bool:
        if isinstance(other, Duration):
            return self.seconds <= other.seconds
        return NotImplemented

    def __add__(self, other) -> "Duration":
        if isinstance(other, Duration):
            return Duration(self.seconds + other.seconds)
        return NotImplemented

    def __sub__(self, other) -> "Duration":
        if isinstance(other, Duration):
            if self.seconds < other.seconds:
                raise ValueError("빼는 기록이 더 깁니다")
            return Duration(self.seconds - other.seconds)
        return NotImplemented

    def __mul__(self, other) -> "Duration":
        if isinstance(other, int):
            return Duration(self.seconds * other)
        return NotImplemented

    def __rmul__(self, other) -> "Duration":
        return self.__mul__(other)

    def __radd__(self, other) -> "Duration":
        if isinstance(other, int) and other == 0:
            return Duration(self.seconds)
        return NotImplemented

    def __bool__(self) -> bool:
        return self.seconds > 0

    def __truediv__(self, other):
        if isinstance(other, int):
            if other == 0:
                raise ZeroDivisionError("0으로 나눌 수 없습니다")
            return Duration(self.seconds // other)
        if isinstance(other, Duration):
            return self.seconds / other.seconds
        return NotImplemented


class Lap(Duration):
    def __init__(self, number: int, seconds: int) -> None:
        super().__init__(seconds)
        self.number = number

    def __str__(self) -> str:
        return f"{self.number}바퀴 {super().__str__()}"

    def __repr__(self) -> str:
        return f"Lap({self.number}, {self.seconds})"


# ---- 여기서부터 작성하세요. ----
class RunLog:
    def __init__(self) -> None:
        raise NotImplementedError

    def add(self, record: Duration) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def __getitem__(self, i: int) -> Duration:
        raise NotImplementedError

    def __contains__(self, record) -> bool:
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError

    def best(self) -> Optional[Duration]:
        raise NotImplementedError

    def total(self) -> Duration:
        raise NotImplementedError
