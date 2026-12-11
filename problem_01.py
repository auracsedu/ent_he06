"""
문제 1. 기록 한 개 (__init__, __str__, __repr__)

이번 숙제의 소재는 **달리기 기록**입니다. 1번에서 만든 클래스 Duration 에
매직 메서드를 한두 개씩 더해 가며 8번까지 갑니다.

초 단위 시간 seconds 를 받아 기록 하나를 나타내는 클래스 Duration 을 작성하세요.

    Duration(seconds)   seconds 를 속성 seconds 에 둡니다.
                        seconds 가 int 가 아니거나 0보다 작으면 ValueError.
    str(d)              __str__.  사람이 읽는 꼴
                          1시간(3600초) 미만이면  "분:초"       예: "2:05", "0:59"
                          1시간 이상이면          "시:분:초"    예: "1:02:03"
                        초는 항상 두 자리, "시:분:초" 의 분도 두 자리입니다.
    repr(d)             __repr__. "Duration(125)" 꼴. 그대로 실행하면 같은 기록이
                        만들어지는 꼴입니다.

예시
    d = Duration(125)
    d.seconds                -> 125
    str(d)                   -> "2:05"
    print(d)                 -> 2:05            # print 는 str() 을 부릅니다
    f"기록: {d}"             -> "기록: 2:05"     # f-문자열도 str() 을 부릅니다
    repr(d)                  -> "Duration(125)"
    str(Duration(0))         -> "0:00"
    str(Duration(3723))      -> "1:02:03"
    str(Duration(36000))     -> "10:00:00"
    [Duration(5), Duration(70)]     -> [Duration(5), Duration(70)]   # 리스트 안에서는 repr
    Duration(-1)             -> ValueError
    Duration(2.5)            -> ValueError

매직 메서드로 생각하는 법
    __str__ 과 __repr__ 은 내가 직접 부르지 않습니다. str(d), print(d), f"{d}" 를 쓰면
    파이썬이 d.__str__() 을 부르고, repr(d) 나 리스트 안의 d 를 보여 줄 때는
    d.__repr__() 를 부릅니다. 둘 다 문자열을 "돌려주기만" 합니다. print 하지 않습니다.

힌트
    - 분과 초는 divmod(seconds, 60) 한 번으로 나옵니다. 시간도 같은 방법으로.
    - 두 자리로 채우기는 f"{s:02d}" 입니다.
    - "int 가 아니면" 은 isinstance 로 확인합니다. 0 과 크기 비교를 하기 전에 해야
      문자열이 들어와도 TypeError 가 아니라 ValueError 가 납니다.
"""


class Duration:
    def __init__(self, seconds: int) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError
