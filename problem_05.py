"""
문제 5. 페이스 (__truediv__ 의 두 갈래)

문제 4의 Duration 에 나누기 하나를 더합니다. 위쪽은 완성되어 있습니다.
달리기에서 페이스는 "1km 를 몇 분에 달렸나" 입니다. 5km 를 25분에 달리면 페이스는
5:00 입니다.

    a / n     other 가 int 이면     a 를 n 으로 나눈 "새" Duration. 초 이하는 버립니다.
                                    n 이 0 이면 ZeroDivisionError.
    a / b     other 가 Duration 이면  a 가 b 의 몇 배인지 float 로 돌려줍니다.
                                    (b 가 0초면 ZeroDivisionError. 저절로 납니다)
    그 밖의 타입이면 NotImplemented.

예시
    run = Duration(1500)             # 25:00
    run / 5                  -> Duration(300)     # 5km 를 달렸다면 페이스 5:00
    str(run / 7)             -> "3:34"            # 1500 // 7 = 214초
    run / 0                  -> ZeroDivisionError
    Duration(600) / Duration(1200)   -> 0.5       # 10분은 20분의 0.5배
    Duration(1500) / Duration(1200)  -> 1.25
    run / 2.5                -> TypeError
    run                      -> Duration(1500)    # 그대로

매직 메서드로 생각하는 법
    a / b 는 a.__truediv__(b) 입니다. (// 는 __floordiv__ 인데 이번에는 안 만듭니다.)
    같은 / 기호라도 other 의 타입에 따라 하는 일이 다를 수 있습니다.
        기록 / 정수   -> 기록       (25분을 5등분하면 5분)
        기록 / 기록   -> 그냥 수    (25분은 20분의 1.25배)
    시간 ÷ 시간은 단위가 없는 수가 된다는, 물리에서 익숙한 이야기와 같습니다.

힌트
    - isinstance 로 갈래를 셋(int, Duration, 그 밖) 으로 나눕니다.
    - 정수 나누기는 // 를 쓰면 "초 이하 버리기" 가 됩니다. / 를 쓰면 float 가 되어
      Duration 의 __init__ 이 ValueError 를 냅니다.
"""


class Duration:
    # ---- 아래는 완성된 메서드입니다. 고치지 마세요. ----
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

    # ---- 여기서부터 작성하세요. ----
    def __truediv__(self, other):
        raise NotImplementedError
