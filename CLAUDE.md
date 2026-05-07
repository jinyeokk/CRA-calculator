# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Python 실행 파일 경로: `C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\python.exe`

```powershell
# 전체 테스트 실행
python -m pytest test_calculator.py -v

# 단일 테스트 실행
python -m pytest test_calculator.py::test_add_integers -v

# 커버리지 포함 실행 (수용 기준: line coverage 100%)
python -m pytest test_calculator.py -v --cov=calculator --cov-report=term-missing
```

외부 의존성 없음 — 표준 라이브러리(`math`)만 사용한다. 패키지 설치 불필요.

## Architecture

단일 클래스(`Calculator`) + 단위 테스트로 구성된 프로젝트.

**`calculator.py`**
- `_validate(*args)`: 모든 public 메서드 진입 시 타입 검사. `isinstance(v, (int, float))`로 검사하며 bool은 int 서브클래스이므로 통과.
- `_record(operation, operands, result)`: 연산마다 `{"operation", "operands", "result"}` 형식으로 `_history`에 append.
- `get_history()`: `list(self._history)` — 얕은 복사본 반환(PRD 3.4). 외부에서 반환값을 변조해도 내부 이력은 보존된다.
- `divide` / `modulo`: `b == 0` 체크 → `ZeroDivisionError`. `sqrt`: `a < 0` 체크 → `ValueError`. 두 검사 모두 `_validate` 호출 이후에 수행된다.

**`test_calculator.py`**
- `@pytest.fixture def calc()` 단일 픽스처로 모든 테스트에 독립된 인스턴스 제공.
- 부동소수점 비교는 `pytest.approx` 사용. 정수 비교만 `==` 직접 사용.
- 36개 테스트 케이스 (기본 연산 12, 확장 연산 8, 예외 처리 10, 이력 6).

## Verify Harness (`.claude/agents/`)

새 기능 추가 또는 PRD 변경 시 다음 순서로 서브에이전트를 실행한다:

```
1. consistency-verifier  — PRD ↔ PLAN 문서 간 충돌·누락·모호성 검증 (FAIL이면 중단)
2. ai-action             — PLAN 기반 코드 및 테스트 생성
3. compliance-verifier   — 요구사항 항목별 구현 대조 (정적)   ┐ 병렬 실행
   test-verifier         — pytest 실행 및 커버리지 검증       ┘
```

각 에이전트는 **검증 전용**(compliance-verifier, consistency-verifier, test-verifier)과 **생성 가능**(ai-action)으로 tool 권한이 구분되어 있다.

## Key Documents

| 파일 | 역할 |
|------|------|
| `PRD.md` | 기능(F-01~F-10)·예외(E-01~E-03)·인터페이스 명세·수용 기준 |
| `PLAN.md` | 구현 설계, 테스트 케이스 목록, PRD 수용 기준 매핑 |
