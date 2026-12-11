"""
문제 4. 합계와 참거짓 (__radd__, __bool__)

문제 3의 Duration 에 메서드 두 개를 더합니다. 위쪽은 완성되어 있습니다.

(1) sum() 이 되게 하기
    __radd__(self, other)   other 가 정수 0 이면 self 와 같은 초의 "새" Duration.
                            그 밖에는 NotImplemented.

(2) 참거짓
    __bool__(self)          0초 기록이면 False, 아니면 True.

예시
    laps = [Duration(95), Duration(102), Duration(99)]
    sum(laps)                -> Duration(296)
    str(sum(laps))           -> "4:56"
    0 + Duration(10)         -> Duration(10)
    5 + Duration(10)         -> TypeError        # 0 말고는 안 됩니다

    bool(Duration(0))        -> False
    bool(Duration(1))        -> True
    if Duration(0): ...                          # 실행되지 않습니다
    [d for d in [Duration(0), Duration(7), Duration(0)] if d]    -> [Duration(7)]

매직 메서드로 생각하는 법
    (1) sum(laps) 는 사실 0 + laps[0] + laps[1] + ... 입니다. 시작값이 정수 0 이에요.
    맨 처음 0 + laps[0] 에서 파이썬은 (0).__add__(laps[0]) 을 부르고, int 는 Duration 을
    모르니 NotImplemented. 그러면 문제 3의 __rmul__ 처럼 laps[0].__radd__(0) 을
    물어봅니다. 여기서 "0 을 더하면 나 자신" 이라고 답해 주면 그 뒤는 Duration 끼리의
    + 라서 문제 3의 __add__ 가 해 줍니다.
    (빈 리스트의 sum([]) 은 더할 것이 없으니 그냥 0 이 나옵니다. 그건 괜찮습니다.)

    (2) if d:, while d:, bool(d), and/or 는 d.__bool__() 을 부릅니다. __bool__ 이 없는
    객체는 언제나 참입니다. 0, "", [] 이 거짓인 것도 int, str, list 가 각자 __bool__
    (또는 __len__)을 갖고 있기 때문입니다.

힌트
    - "정수 0 인지" 는 isinstance 와 == 0 두 조건입니다. 0.0 같은 실수는 받지 않습니다.
    - __bool__ 은 반드시 bool 을 돌려줘야 합니다. 정수를 돌려주면 TypeError 가 납니다.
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

    # ---- 여기서부터 작성하세요. ----
    def __radd__(self, other) -> "Duration":
        raise NotImplementedError

    def __bool__(self) -> bool:
        raise NotImplementedError
