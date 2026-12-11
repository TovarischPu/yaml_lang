"""Тесты префиксных выражений @{...} и всех операций."""
import pytest
from src.errors import SemanticError
from src.translator import translate

def value_of(expr):
    return translate(f"set a = {expr}")["a"]

@pytest.mark.parametrize(
    ("expr", "expected"),
    [
        ("@{+ 0x2 0x3}", 5),
        ("@{- 0xA 0x4}", 6),
        ("@{- 0x1 0x2}", -1),
        ("@{mod 0xA 0x3}", 1),
        ("@{mod 0x10 0x8}", 0),
        ("@{min 0x5 0x3}", 3),
        ("@{min 0x9 0x2 0x7 0x4}", 2),
        ("@{+ #(0x1) #(0x2, 0x3)}", [1, 2, 3]),
        ("@{+ #() #(0x2)}", [2]),
    ],
)
def test_operations(expr, expected):
    assert value_of(expr) == expected


def test_nested_expressions():
    text = "set a = @{+ @{mod 0xA 0x3} @{min 0x2 0x5}}"
    assert translate(text) == {"a": 3}

def test_names_as_operands():
    text = "set x = 0x5 set y = 0x2 set z = @{mod x y}"
    assert translate(text) == {"x": 5, "y": 2, "z": 1}

@pytest.mark.parametrize(
    ("expr", "fragment"),
    [
        ("@{mul 0x2 0x3}", "неизвестная операция"),
        ("@{+ 0x1}", "требует 2"),
        ("@{min 0x1}", "не менее 2"),
        ("@{mod 0x5 0x0}", "деление на ноль"),
        ("@{+ 0x1 #(0x2)}", "два числа или два массива"),
    ],
)
def test_operation_errors(expr, fragment):
    with pytest.raises(SemanticError) as exc:
        translate(f"set a = {expr}")
    assert fragment in str(exc.value)