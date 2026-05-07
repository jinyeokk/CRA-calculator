import math


class Calculator:
    def __init__(self):
        self._history: list[dict] = []

    # ------------------------------------------------------------------
    # 내부 헬퍼
    # ------------------------------------------------------------------

    def _validate(self, *args) -> None:
        """모든 public 메서드 진입 시 타입 검사 (E-03).

        int 및 float 만 허용한다. bool 은 int 의 서브클래스이므로
        isinstance 검사를 통과하며 별도 제외 처리 없이 허용된다.
        """
        for v in args:
            if not isinstance(v, (int, float)):
                raise TypeError(f"숫자 타입(int 또는 float)이어야 합니다: {type(v)}")

    def _record(self, operation: str, operands: tuple, result: int | float) -> None:
        """연산 결과를 이력에 추가한다 (F-08, PRD 3.3)."""
        self._history.append({"operation": operation, "operands": operands, "result": result})

    # ------------------------------------------------------------------
    # 기본 산술 연산 (F-01 ~ F-04)
    # ------------------------------------------------------------------

    def add(self, a: int | float, b: int | float) -> int | float:
        """두 수를 더한 결과를 반환한다 (F-01)."""
        self._validate(a, b)
        result = a + b
        self._record("add", (a, b), result)
        return result

    def subtract(self, a: int | float, b: int | float) -> int | float:
        """첫 번째 수에서 두 번째 수를 뺀 결과를 반환한다 (F-02)."""
        self._validate(a, b)
        result = a - b
        self._record("subtract", (a, b), result)
        return result

    def multiply(self, a: int | float, b: int | float) -> int | float:
        """두 수를 곱한 결과를 반환한다 (F-03)."""
        self._validate(a, b)
        result = a * b
        self._record("multiply", (a, b), result)
        return result

    def divide(self, a: int | float, b: int | float) -> float:
        """첫 번째 수를 두 번째 수로 나눈 결과를 반환한다 (F-04).

        b == 0 이면 ZeroDivisionError 를 발생시킨다 (E-01).
        Python 의 / 연산자는 항상 float 를 반환한다.
        """
        self._validate(a, b)
        if b == 0:
            raise ZeroDivisionError("0으로 나눌 수 없습니다")
        result = a / b
        self._record("divide", (a, b), result)
        return result

    # ------------------------------------------------------------------
    # 확장 연산 (F-05 ~ F-07)
    # ------------------------------------------------------------------

    def power(self, base: int | float, exp: int | float) -> int | float:
        """밑수를 지수만큼 거듭제곱한 결과를 반환한다 (F-05)."""
        self._validate(base, exp)
        result = base ** exp
        self._record("power", (base, exp), result)
        return result

    def sqrt(self, a: int | float) -> float:
        """주어진 수의 제곱근을 반환한다 (F-06).

        a < 0 이면 ValueError 를 발생시킨다 (E-02).
        """
        self._validate(a)
        if a < 0:
            raise ValueError("음수의 제곱근은 정의되지 않습니다")
        result = math.sqrt(a)
        self._record("sqrt", (a,), result)
        return result

    def modulo(self, a: int | float, b: int | float) -> int | float:
        """첫 번째 수를 두 번째 수로 나눈 나머지를 반환한다 (F-07).

        b == 0 이면 ZeroDivisionError 를 발생시킨다 (E-01).
        """
        self._validate(a, b)
        if b == 0:
            raise ZeroDivisionError("0으로 나눌 수 없습니다")
        result = a % b
        self._record("modulo", (a, b), result)
        return result

    # ------------------------------------------------------------------
    # 이력 관리 (F-09, F-10)
    # ------------------------------------------------------------------

    def get_history(self) -> list[dict]:
        """저장된 연산 이력의 얕은 복사본을 반환한다 (F-09, PRD 3.4)."""
        return list(self._history)

    def clear_history(self) -> None:
        """저장된 연산 이력을 전부 삭제한다 (F-10)."""
        self._history = []
