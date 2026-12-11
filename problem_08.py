"""
문제 8. 목표 기록 (__call__: 객체를 함수처럼)

"5분 안에 들어오면 통과" 같은 목표를 객체로 만듭니다. Duration, Lap, RunLog 는
완성되어 있습니다(문제 7까지의 답).

    Goal(target)        목표 기록 target(Duration) 을 속성 target 에 둡니다.
                        지금까지 검사한 수 checked, 통과한 수 passed 는 0 에서 시작.
    goal(record)        __call__. record 가 target 이하(같아도 통과)면 True, 아니면
                        False. 부를 때마다 checked 를 1 늘리고, 통과면 passed 도 1 늘림.
    rate()              통과 비율 passed / checked (float). 검사한 적이 없으면 0.0.
    repr(goal)          "Goal(Duration(300))" 꼴.

예시
    goal = Goal(Duration(300))
    goal(Duration(290))      -> True
    goal(Duration(300))      -> True          # 같아도 통과
    goal(Lap(3, 320))        -> False
    goal.checked, goal.passed        -> 3, 2
    goal.rate()              -> 0.6666666666666666

    log = RunLog()
    for s in [310, 295, 300, 330]:
        log.add(Duration(s))
    g = Goal(Duration(300))
    list(filter(g, log))     -> [Duration(295), Duration(300)]
    g.checked, g.passed      -> 4, 2
    any(map(Goal(Duration(200)), log))   -> False
    repr(g)                  -> "Goal(Duration(300))"

매직 메서드로 생각하는 법
    goal(record) 라고 쓰면 파이썬은 goal.__call__(record) 를 부릅니다. 괄호를 붙여
    부를 수 있으니 filter, map, sorted 의 key 처럼 "함수를 받는 자리" 에 그대로
    넘길 수 있습니다.

    그냥 함수 def under_5min(record): ... 로도 되는데 왜 객체로 만들까요?
        - 목표 시간이 300초로 박혀 있지 않고, Goal(Duration(240)) 처럼 바꿔 만들 수 있습니다.
        - 몇 번 검사했고 몇 번 통과했는지 "기억" 할 수 있습니다. 함수는 부를 때마다
          처음부터 시작하지만 객체는 속성을 갖고 있으니까요.
    "설정과 기억을 가진 함수" 가 필요할 때 __call__ 이 있는 클래스를 씁니다.

힌트
    - 비교는 record <= self.target 입니다. 문제 2의 __le__ 가 해 줍니다.
    - 검사 수는 통과하든 말든 늘어납니다. 어느 줄이 if 안에 들어가야 하는지 생각하세요.
"""


from typing import Optional


# ---- 아래 Duration, Lap, RunLog은(는) 완성된 코드입니다. 고치지 마세요. ----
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


class RunLog:
    def __init__(self) -> None:
        self.records = []

    def add(self, record: Duration) -> None:
        self.records.append(record)

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, i: int) -> Duration:
        return self.records[i]

    def __contains__(self, record) -> bool:
        return record in self.records

    def __iter__(self):
        return iter(self.records)

    def __repr__(self) -> str:
        return f"RunLog({self.records!r})"

    def best(self) -> Optional[Duration]:
        if len(self) == 0:
            return None
        return min(self)

    def total(self) -> Duration:
        return sum(self, Duration(0))


# ---- 여기서부터 작성하세요. ----
class Goal:
    def __init__(self, target: Duration) -> None:
        raise NotImplementedError

    def __call__(self, record: Duration) -> bool:
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError

    def rate(self) -> float:
        raise NotImplementedError
