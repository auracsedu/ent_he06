"""
문제 6. 바퀴 기록 (상속: super().__init__, 덮어쓰기)

트랙을 돌 때는 "몇 번째 바퀴" 인지도 같이 적습니다. Duration 을 상속받아
바퀴 기록 Lap 을 작성하세요. Duration 은 문제 5까지의 답으로 완성되어 있습니다.

    class Lap(Duration):
        Lap(number, seconds)   Duration 의 __init__ 으로 seconds 를 설정한 뒤
                               바퀴 번호 number 를 덧붙입니다.
        str(lap)               "3바퀴 1:35" 꼴. 뒷부분은 Duration 의 __str__ 결과.
        repr(lap)              "Lap(3, 95)" 꼴.

    비교, 더하기, sum, 나누기는 Duration 에 이미 있으므로 Lap 에 다시 쓰지 않습니다.

예시
    lap = Lap(3, 95)
    lap.number, lap.seconds  -> 3, 95
    str(lap)                 -> "3바퀴 1:35"
    repr(lap)                -> "Lap(3, 95)"
    isinstance(lap, Duration)        -> True      # 바퀴 기록도 기록입니다
    Lap(1, -5)               -> ValueError        # 검사도 물려받습니다

    laps = [Lap(1, 98), Lap(2, 95), Lap(3, 101)]
    min(laps)                -> Lap(2, 95)        # __lt__ 를 물려받음
    sum(laps)                -> Duration(294)     # __radd__, __add__ 를 물려받음
    Lap(1, 98) + Lap(2, 95)  -> Duration(193)     # Lap 이 아니라 Duration 입니다
    Lap(1, 60) == Duration(60)       -> True      # __eq__ 는 초만 비교합니다

상속으로 생각하는 법
    class Lap(Duration): 라고 쓰면 Lap 은 Duration 의 메서드를 모두 물려받습니다.
    lap < other 를 하면 파이썬은 Lap 에서 __lt__ 를 찾고, 없으면 Duration 에서 찾습니다.

    (1) super().__init__(seconds) 는 부모의 __init__ 을 부릅니다. 검사와 self.seconds
        설정을 부모에게 맡기고, 자기 것(number)만 덧붙입니다.
    (2) Lap 에도 __str__ 을 만들면 Lap 에서는 Lap 의 것이 쓰입니다(덮어쓰기).
        super().__str__() 로 부모의 결과를 받아 앞에 "3바퀴 " 를 붙이면 됩니다.

    Lap + Lap 이 Duration 이 되는 이유: 물려받은 __add__ 가 Duration(...) 을 만들어
    돌려주기 때문입니다. "두 바퀴를 더한 것" 은 어느 한 바퀴가 아니니 오히려 맞습니다.

힌트
    - __init__ 에서 self.seconds = seconds 를 다시 쓰지 않습니다. 음수 검사도 부모가 합니다.
    - 테스트는 Lap 안에 __lt__, __add__ 같은 것을 다시 만들지 않았는지도 확인합니다.
"""


# ---- 아래 Duration은(는) 완성된 코드입니다. 고치지 마세요. ----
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


# ---- 여기서부터 작성하세요. ----
class Lap(Duration):
    def __init__(self, number: int, seconds: int) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError
