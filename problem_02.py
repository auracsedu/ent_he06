"""
문제 2. 기록 비교 (__eq__, __lt__, __le__)

문제 1의 Duration 에 비교 메서드 세 개를 더합니다. __init__, __str__, __repr__ 는
완성되어 있습니다(문제 1의 답).

    a == b      __eq__(self, other)   other 가 Duration 이면 초가 같을 때 True.
                                      Duration 이 아니면 NotImplemented 를 돌려줍니다.
    a < b       __lt__(self, other)   other 가 Duration 이면 a 가 더 짧을 때 True.
                                      Duration 이 아니면 NotImplemented.
    a <= b      __le__(self, other)   a 가 더 짧거나 같을 때 True. 나머지는 __lt__ 와 같음.

예시
    a = Duration(300)
    a == Duration(300)       -> True
    a == Duration(301)       -> False
    a != Duration(301)       -> True        # != 는 따로 만들지 않아도 됩니다
    a == 300                 -> False       # 기록과 정수는 다른 것으로 봅니다
    a < Duration(301)        -> True
    a <= Duration(300)       -> True
    a > Duration(200)        -> True        # __gt__ 를 만들지 않아도 됩니다
    a < 300                  -> TypeError   # 기록과 정수는 크기를 비교할 수 없습니다

    rs = [Duration(310), Duration(295), Duration(330)]
    sorted(rs)               -> [Duration(295), Duration(310), Duration(330)]
    min(rs), max(rs)         -> Duration(295), Duration(330)
    Duration(330) in rs      -> True        # in 도 == 를 씁니다

매직 메서드로 생각하는 법
    a == b 라고 쓰면 파이썬은 a.__eq__(b) 를 부릅니다. __eq__ 를 만들지 않은 클래스는
    "같은 객체인가(is)"로만 비교해서, 같은 300초라도 False 가 나옵니다.

    NotImplemented 는 "나는 이 비교를 모르겠다"는 특별한 값입니다. raise 가 아니라
    return 합니다. 파이썬은 이 값을 받으면 상대편에게 한 번 더 물어보고, 그래도 모르면
        ==  이면 False 로 정하고,
        <   이면 TypeError 를 냅니다.
    그래서 a == 300 은 False, a < 300 은 TypeError 가 됩니다. 둘 다 여러분이 직접
    False 나 TypeError 를 만들 필요가 없습니다.

    sorted, min, max 는 원소를 < 로만 비교합니다. __lt__ 하나로 정렬이 됩니다.
    a > b 는 파이썬이 b < a 로 뒤집어 부르고, a >= b 는 b <= a 로 뒤집어 부릅니다.

힌트
    - 세 메서드 모두 "isinstance 로 갈라서, 아니면 NotImplemented" 의 같은 뼈대입니다.
    - 테스트는 결과를 is True / is False 로 확인합니다. 진짜 bool 을 돌려주세요.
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

    # ---- 여기서부터 작성하세요. ----
    def __eq__(self, other) -> bool:
        raise NotImplementedError

    def __lt__(self, other) -> bool:
        raise NotImplementedError

    def __le__(self, other) -> bool:
        raise NotImplementedError
