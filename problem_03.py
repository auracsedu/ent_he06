"""
문제 3. 기록 계산 (__add__, __sub__, __mul__, __rmul__)

문제 2의 Duration 에 계산 메서드 네 개를 더합니다. 위쪽은 완성되어 있습니다.

    a + b     __add__(self, other)    두 기록을 더한 "새" Duration.
    a - b     __sub__(self, other)    a 에서 b 를 뺀 "새" Duration.
                                      b 가 a 보다 길면 ValueError.
    a * n     __mul__(self, other)    기록을 정수 n 배 한 "새" Duration.
    n * a     __rmul__(self, other)   정수가 왼쪽에 와도 같은 결과.

    네 메서드 모두 self 와 other 를 바꾸지 않습니다. 더하기·빼기의 other 는 Duration,
    곱하기의 other 는 int 만 받습니다. 그 밖의 타입이면 NotImplemented 를 돌려줍니다.

예시
    a = Duration(300)        # 5:00
    b = Duration(125)        # 2:05
    a + b                    -> Duration(425)
    a - b                    -> Duration(175)
    b - a                    -> ValueError     # 기록은 음수가 될 수 없습니다
    a * 3                    -> Duration(900)
    3 * a                    -> Duration(900)
    a                        -> Duration(300)  # a 는 그대로
    str(a + b)               -> "7:05"         # 결과도 Duration 이라 str 이 됩니다
    (a + b) * 2 == Duration(850)    -> True    # 문제 2의 == 가 그대로 쓰입니다
    a + 60                   -> TypeError      # 정수 60 은 기록이 아닙니다
    a * 1.5                  -> TypeError      # 소수배는 다루지 않습니다

매직 메서드로 생각하는 법
    a + b 는 a.__add__(b), a * 3 은 a.__mul__(3) 입니다.
    3 * a 는 어떨까요? 왼쪽이 int 라서 파이썬은 먼저 (3).__mul__(a) 를 부릅니다.
    int 는 Duration 을 모르니 NotImplemented 를 돌려주고, 그러면 파이썬이 오른쪽에게
    "뒤집은" 메서드 a.__rmul__(3) 을 물어봅니다. r 은 right(오른쪽)입니다.
    곱하기는 순서가 상관없으니 __rmul__ 은 __mul__ 과 같은 일을 하면 됩니다.

    기록 같은 "값" 객체의 계산은 자기를 바꾸지 않고 새 객체를 만들어 돌려줍니다.
    a + b 를 했더니 a 가 바뀌어 있으면 이상하겠지요.

힌트
    - 결과는 Duration(새 초) 로 만듭니다.
    - __sub__ 에서 "더 길면 ValueError" 는 직접 검사해도 되고, Duration(음수) 가 이미
      ValueError 를 낸다는 것을 이용해도 됩니다.
    - __rmul__ 은 한 줄입니다. 이미 만든 메서드를 부르세요.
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

    # ---- 여기서부터 작성하세요. ----
    def __add__(self, other) -> "Duration":
        raise NotImplementedError

    def __sub__(self, other) -> "Duration":
        raise NotImplementedError

    def __mul__(self, other) -> "Duration":
        raise NotImplementedError

    def __rmul__(self, other) -> "Duration":
        raise NotImplementedError
