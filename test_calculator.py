"""단위 테스트: Calculator 클래스 (PLAN §4.2 기준 37개 케이스)"""
import math

import pytest

from calculator import Calculator


# ----------------------------------------------------------------------
# 픽스처 (PLAN §4.1)
# ----------------------------------------------------------------------

@pytest.fixture
def calc():
    return Calculator()


# ----------------------------------------------------------------------
# F-01: 덧셈 (add) — 3종
# ----------------------------------------------------------------------

def test_add_integers(calc):
    assert calc.add(3, 5) == 8

def test_add_floats(calc):
    assert calc.add(1.5, 2.5) == 4.0

def test_add_mixed(calc):
    assert calc.add(3, 1.5) == 4.5


# ----------------------------------------------------------------------
# F-02: 뺄셈 (subtract) — 3종
# ----------------------------------------------------------------------

def test_subtract_integers(calc):
    assert calc.subtract(10, 4) == 6

def test_subtract_negative_result(calc):
    assert calc.subtract(3, 10) == -7

def test_subtract_floats(calc):
    assert calc.subtract(5.5, 2.0) == pytest.approx(3.5)


# ----------------------------------------------------------------------
# F-03: 곱셈 (multiply) — 3종
# ----------------------------------------------------------------------

def test_multiply_integers(calc):
    assert calc.multiply(4, 5) == 20

def test_multiply_by_zero(calc):
    assert calc.multiply(7, 0) == 0

def test_multiply_floats(calc):
    assert calc.multiply(2.0, 3.0) == 6.0


# ----------------------------------------------------------------------
# F-04: 나눗셈 (divide) — 3종
# ----------------------------------------------------------------------

def test_divide_integers(calc):
    assert calc.divide(10, 4) == pytest.approx(2.5)

def test_divide_floats(calc):
    assert calc.divide(7.5, 2.5) == pytest.approx(3.0)

def test_divide_returns_float(calc):
    result = calc.divide(6, 2)
    assert result == 3.0
    assert isinstance(result, float)


# ----------------------------------------------------------------------
# F-05: 거듭제곱 (power) — 3종
# ----------------------------------------------------------------------

def test_power_positive(calc):
    assert calc.power(2, 10) == 1024

def test_power_zero_exp(calc):
    assert calc.power(5, 0) == 1

def test_power_float_exp(calc):
    assert calc.power(4, 0.5) == pytest.approx(2.0)


# ----------------------------------------------------------------------
# F-06: 제곱근 (sqrt) — 3종
# ----------------------------------------------------------------------

def test_sqrt_perfect_square(calc):
    assert calc.sqrt(9) == pytest.approx(3.0)

def test_sqrt_float(calc):
    assert calc.sqrt(2.0) == pytest.approx(math.sqrt(2.0))

def test_sqrt_zero(calc):
    assert calc.sqrt(0) == 0.0


# ----------------------------------------------------------------------
# F-07: 나머지 (modulo) — 2종
# ----------------------------------------------------------------------

def test_modulo_integers(calc):
    assert calc.modulo(10, 3) == 1

def test_modulo_floats(calc):
    assert calc.modulo(5.5, 2.0) == pytest.approx(1.5)


# ----------------------------------------------------------------------
# E-01: ZeroDivisionError — 2종
# ----------------------------------------------------------------------

def test_divide_by_zero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.divide(5, 0)

def test_modulo_by_zero(calc):
    with pytest.raises(ZeroDivisionError):
        calc.modulo(5, 0)


# ----------------------------------------------------------------------
# E-02: ValueError — 1종
# ----------------------------------------------------------------------

def test_sqrt_negative(calc):
    with pytest.raises(ValueError):
        calc.sqrt(-4)


# ----------------------------------------------------------------------
# E-03: TypeError — 7종 (각 연산 메서드별 1종)
# ----------------------------------------------------------------------

def test_add_type_error(calc):
    with pytest.raises(TypeError):
        calc.add("a", 1)

def test_subtract_type_error(calc):
    with pytest.raises(TypeError):
        calc.subtract(1, None)

def test_multiply_type_error(calc):
    with pytest.raises(TypeError):
        calc.multiply([], 2)

def test_divide_type_error(calc):
    with pytest.raises(TypeError):
        calc.divide(1, "b")

def test_power_type_error(calc):
    with pytest.raises(TypeError):
        calc.power("a", 2)

def test_sqrt_type_error(calc):
    with pytest.raises(TypeError):
        calc.sqrt("b")

def test_modulo_type_error(calc):
    with pytest.raises(TypeError):
        calc.modulo([], 2)


# ----------------------------------------------------------------------
# F-08 ~ F-10: 이력 기능 — 5종 + 타입 보존 1종
# ----------------------------------------------------------------------

def test_history_recorded_after_add(calc):
    calc.add(3, 5)
    history = calc.get_history()
    assert len(history) == 1
    assert history[0]["operation"] == "add"

def test_history_records_all_operations(calc):
    calc.add(1, 2)
    calc.subtract(5, 3)
    calc.multiply(4, 5)
    assert len(calc.get_history()) == 3

def test_history_format(calc):
    calc.add(3, 5)
    entry = calc.get_history()[0]
    assert entry == {"operation": "add", "operands": (3, 5), "result": 8}

def test_get_history_returns_copy(calc):
    calc.add(1, 2)
    history_copy = calc.get_history()
    # 반환된 복사본에 항목을 추가해도 내부 이력이 변경되지 않아야 한다
    history_copy.append({"operation": "fake", "operands": (), "result": 0})
    assert len(calc.get_history()) == 1

def test_add_int_type_preserved(calc):
    """PRD 3.2: int + int 결과는 int 타입이어야 한다."""
    result = calc.add(3, 5)
    assert isinstance(result, int)

def test_clear_history(calc):
    calc.add(1, 2)
    calc.clear_history()
    assert calc.get_history() == []
