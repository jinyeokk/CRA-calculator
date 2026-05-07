# Calculator 클래스 PRD (Product Requirements Document)

## 1. 개요

### 1.1 목적
재사용 가능한 Calculator 클래스를 구현하여 기본 산술 연산 및 확장 연산을 지원한다.

### 1.2 범위
단일 Calculator 클래스와 이를 검증하는 단위 테스트로 구성된다.

---

## 2. 기능 요구사항

### 2.1 기본 산술 연산

| ID | 기능 | 설명 |
|----|------|------|
| F-01 | 덧셈 (add) | 두 수를 더한 결과를 반환한다 |
| F-02 | 뺄셈 (subtract) | 첫 번째 수에서 두 번째 수를 뺀 결과를 반환한다 |
| F-03 | 곱셈 (multiply) | 두 수를 곱한 결과를 반환한다 |
| F-04 | 나눗셈 (divide) | 첫 번째 수를 두 번째 수로 나눈 결과를 반환한다 |

### 2.2 확장 연산

| ID | 기능 | 설명 |
|----|------|------|
| F-05 | 거듭제곱 (power) | 밑수를 지수만큼 거듭제곱한 결과를 반환한다 |
| F-06 | 제곱근 (sqrt) | 주어진 수의 제곱근을 반환한다 |
| F-07 | 나머지 (modulo) | 첫 번째 수를 두 번째 수로 나눈 나머지를 반환한다 |

### 2.3 계산 이력

| ID | 기능 | 설명 |
|----|------|------|
| F-08 | 이력 저장 | 수행된 모든 연산과 결과를 내부에 누적 저장한다 |
| F-09 | 이력 조회 (get_history) | 저장된 연산 이력 전체를 반환한다 |
| F-10 | 이력 초기화 (clear_history) | 저장된 연산 이력을 전부 삭제한다 |

---

## 3. 비기능 요구사항

### 3.1 예외 처리

| ID | 조건 | 처리 방식 |
|----|------|-----------|
| E-01 | 0으로 나누기 (divide, modulo) | `ZeroDivisionError` 발생 |
| E-02 | 음수의 제곱근 (sqrt) | `ValueError` 발생 |
| E-03 | 숫자가 아닌 입력 | `TypeError` 발생 |

### 3.2 지원 타입
- 정수 (`int`) 및 부동소수점 (`float`) 모두 지원
- 연산 결과 타입은 Python 표준 규칙을 따른다 (int+int→int, int+float→float 등)

### 3.3 이력 형식
각 이력 항목은 다음 필드를 포함한다:
```
{ "operation": "add", "operands": (3, 5), "result": 8 }
```

### 3.4 이력 반환 불변성
`get_history()`는 내부 리스트의 **얕은 복사본**(`list(self._history)`)을 반환한다.
반환된 리스트에 항목을 추가/삭제해도 내부 이력은 변경되지 않는다.

---

## 4. 기술 스택

- **언어**: Python 3.10+
- **테스트 프레임워크**: pytest
- **외부 의존성**: 없음 (표준 라이브러리만 사용)

---

## 5. 파일 구조

```
calculator/
├── PRD.md
├── calculator.py       # Calculator 클래스 구현
└── test_calculator.py  # 단위 테스트
```

---

## 6. 인터페이스 명세

```python
class Calculator:
    def add(self, a: int | float, b: int | float) -> int | float
    def subtract(self, a: int | float, b: int | float) -> int | float
    def multiply(self, a: int | float, b: int | float) -> int | float
    def divide(self, a: int | float, b: int | float) -> float          # ZeroDivisionError
    def power(self, base: int | float, exp: int | float) -> int | float
    def sqrt(self, a: int | float) -> float                            # ValueError if a < 0
    def modulo(self, a: int | float, b: int | float) -> int | float    # ZeroDivisionError
    def get_history(self) -> list[dict]
    def clear_history(self) -> None
```

---

## 7. 수용 기준 (Acceptance Criteria)

- [ ] 기본 4대 연산(F-01~F-04)이 정수 및 실수 입력에서 정확한 결과를 반환한다
- [ ] 확장 연산(F-05~F-07)이 정확한 결과를 반환한다
- [ ] 0으로 나누기 시 `ZeroDivisionError`가 발생한다
- [ ] 음수 제곱근 시 `ValueError`가 발생한다
- [ ] 잘못된 타입 입력 시 `TypeError`가 발생한다
- [ ] 모든 연산이 이력에 올바르게 기록된다
- [ ] `clear_history` 호출 후 이력이 비어 있다
- [ ] 단위 테스트 커버리지 100% (`pytest --cov=calculator --cov-report=term-missing` line coverage 기준)
