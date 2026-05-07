# Calculator 구현 PLAN

## 1. 목표
PRD 명세를 기반으로 `calculator.py`(구현)와 `test_calculator.py`(단위 테스트)를 작성한다.

---

## 2. 구현 파일: `calculator.py`

### 2.1 클래스 구조

```python
import math

class Calculator:
    def __init__(self):
        self._history: list[dict] = []
```

- `_history`: 연산 이력을 저장하는 내부 리스트 (외부 직접 접근 차단)

### 2.2 타입 검증 헬퍼

모든 public 메서드 진입 시 공통으로 사용할 내부 헬퍼를 작성한다.

```python
def _validate(self, *args) -> None:
    for v in args:
        if not isinstance(v, (int, float)):
            raise TypeError(f"숫자 타입(int 또는 float)이어야 합니다: {type(v)}")
```

- E-03 대응: 모든 연산 메서드가 이 헬퍼를 먼저 호출한다.

### 2.3 이력 기록 헬퍼

```python
def _record(self, operation: str, operands: tuple, result: int | float) -> None:
    self._history.append({"operation": operation, "operands": operands, "result": result})
```

- PRD 3.3의 이력 형식(`operation`, `operands`, `result`)을 그대로 준수한다.

### 2.4 기본 산술 연산 (F-01 ~ F-04)

| 메서드 | 반환 타입 | 예외 | 구현 방식 |
|--------|-----------|------|-----------|
| `add(a, b)` | `int \| float` | TypeError | `return a + b` |
| `subtract(a, b)` | `int \| float` | TypeError | `return a - b` |
| `multiply(a, b)` | `int \| float` | TypeError | `return a * b` |
| `divide(a, b)` | `float` | TypeError, ZeroDivisionError | `b == 0` 체크 후 `return a / b` |

- `divide`: Python의 `/` 연산자는 항상 float를 반환하므로 별도 변환 불필요.
- `divide`: `b == 0`이면 `ZeroDivisionError("0으로 나눌 수 없습니다")` raise (E-01).

### 2.5 확장 연산 (F-05 ~ F-07)

| 메서드 | 반환 타입 | 예외 | 구현 방식 |
|--------|-----------|------|-----------|
| `power(base, exp)` | `int \| float` | TypeError | `return base ** exp` |
| `sqrt(a)` | `float` | TypeError, ValueError | `a < 0` 체크 후 `return math.sqrt(a)` |
| `modulo(a, b)` | `int \| float` | TypeError, ZeroDivisionError | `b == 0` 체크 후 `return a % b` |

- `sqrt`: `a < 0`이면 `ValueError("음수의 제곱근은 정의되지 않습니다")` raise (E-02).
- `modulo`: `b == 0`이면 `ZeroDivisionError("0으로 나눌 수 없습니다")` raise (E-01).

### 2.6 이력 관리 (F-08 ~ F-10)

| 메서드 | 반환 타입 | 설명 |
|--------|-----------|------|
| `get_history()` | `list[dict]` | `self._history`의 얕은 복사본을 반환 (원본 보호) |
| `clear_history()` | `None` | `self._history = []` |

- F-08: 모든 연산 메서드는 `_record` 헬퍼를 통해 이력을 저장한다.
- `get_history`: 내부 리스트 참조를 직접 노출하지 않고 `list(self._history)`를 반환한다.

---

## 3. 구현 순서

1. `Calculator.__init__` 및 `_validate`, `_record` 헬퍼 작성 (F-08, E-03)
2. `add`, `subtract`, `multiply` 구현 (F-01 ~ F-03)
3. `divide` 구현 — ZeroDivisionError 포함 (F-04, E-01)
4. `power`, `sqrt`, `modulo` 구현 — ValueError/ZeroDivisionError 포함 (F-05 ~ F-07, E-01, E-02)
5. `get_history`, `clear_history` 구현 (F-09, F-10)

---

## 4. 테스트 파일: `test_calculator.py`

### 4.1 픽스처

```python
import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()
```

### 4.2 테스트 케이스 목록

#### 기본 산술 연산 (F-01 ~ F-04)

| 테스트명 | 입력 | 기대 결과 | 대응 요구사항 |
|---------|------|-----------|--------------|
| `test_add_integers` | 3, 5 | 8 | F-01 |
| `test_add_floats` | 1.5, 2.5 | 4.0 | F-01 |
| `test_add_mixed` | 3, 1.5 | 4.5 | F-01 |
| `test_subtract_integers` | 10, 4 | 6 | F-02 |
| `test_subtract_negative_result` | 3, 10 | -7 | F-02 |
| `test_subtract_floats` | 5.5, 2.0 | 3.5 | F-02 |
| `test_multiply_integers` | 4, 5 | 20 | F-03 |
| `test_multiply_by_zero` | 7, 0 | 0 | F-03 |
| `test_multiply_floats` | 2.0, 3.0 | 6.0 | F-03 |
| `test_divide_integers` | 10, 4 | 2.5 | F-04 |
| `test_divide_floats` | 7.5, 2.5 | 3.0 | F-04 |
| `test_divide_returns_float` | 6, 2 | 3.0 (float) | F-04 |

#### 확장 연산 (F-05 ~ F-07)

| 테스트명 | 입력 | 기대 결과 | 대응 요구사항 |
|---------|------|-----------|--------------|
| `test_power_positive` | 2, 10 | 1024 | F-05 |
| `test_power_zero_exp` | 5, 0 | 1 | F-05 |
| `test_power_float_exp` | 4, 0.5 | 2.0 | F-05 |
| `test_sqrt_perfect_square` | 9 | 3.0 | F-06 |
| `test_sqrt_float` | 2.0 | ≈1.4142 | F-06 |
| `test_sqrt_zero` | 0 | 0.0 | F-06 |
| `test_modulo_integers` | 10, 3 | 1 | F-07 |
| `test_modulo_floats` | 5.5, 2.0 | 1.5 | F-07 |

#### 예외 처리 (E-01 ~ E-03)

| 테스트명 | 입력 | 기대 예외 | 대응 요구사항 |
|---------|------|-----------|--------------|
| `test_divide_by_zero` | 5, 0 | `ZeroDivisionError` | E-01 |
| `test_modulo_by_zero` | 5, 0 | `ZeroDivisionError` | E-01 |
| `test_sqrt_negative` | -4 | `ValueError` | E-02 |
| `test_add_type_error` | "a", 1 | `TypeError` | E-03 |
| `test_subtract_type_error` | 1, None | `TypeError` | E-03 |
| `test_multiply_type_error` | [], 2 | `TypeError` | E-03 |
| `test_divide_type_error` | 1, "b" | `TypeError` | E-03 |
| `test_power_type_error` | "a", 2 | `TypeError` | E-03 |
| `test_sqrt_type_error` | "b" | `TypeError` | E-03 |
| `test_modulo_type_error` | [], 2 | `TypeError` | E-03 |

#### 이력 기능 (F-08 ~ F-10)

| 테스트명 | 시나리오 | 기대 결과 | 대응 요구사항 |
|---------|---------|-----------|--------------|
| `test_history_recorded_after_add` | add 실행 후 | 이력 1건, operation="add" | F-08 |
| `test_history_records_all_operations` | 3가지 연산 실행 후 | 이력 3건 | F-08 |
| `test_history_format` | add(3,5) 후 | `{"operation":"add","operands":(3,5),"result":8}` | F-08 |
| `test_get_history_returns_copy` | get_history 후 반환값 변조 | 원본 이력 불변 (얕은 복사 확인) | F-09 |
| `test_add_int_type_preserved` | add(3, 5) 결과 타입 | isinstance(result, int) == True | PRD 3.2 |
| `test_clear_history` | 연산 후 clear_history | 이력 빈 리스트 | F-10 |

---

## 5. 파일별 최종 산출물

| 파일 | 내용 |
|------|------|
| `calculator.py` | Calculator 클래스 (~70줄 예상) |
| `test_calculator.py` | 총 37개 테스트 케이스 |

---

## 6. PRD 수용 기준 ↔ PLAN 매핑

| 수용 기준 | PLAN 대응 |
|-----------|-----------|
| 기본 4대 연산 정확성 | §2.4, §4.2 기본 산술 연산 테스트 |
| 확장 연산 정확성 | §2.5, §4.2 확장 연산 테스트 |
| 0으로 나누기 ZeroDivisionError | §2.4 divide, §2.5 modulo, E-01 테스트 |
| 음수 제곱근 ValueError | §2.5 sqrt, E-02 테스트 |
| 잘못된 타입 TypeError | §2.2 _validate 헬퍼, E-03 테스트 |
| 모든 연산 이력 기록 | §2.3 _record 헬퍼, F-08 테스트 |
| clear_history 후 이력 빈 리스트 | §2.6, F-10 테스트 |
| 단위 테스트 커버리지 100% | §4.2 전체 37개 케이스, `pytest --cov=calculator --cov-report=term-missing` line coverage 100% |
