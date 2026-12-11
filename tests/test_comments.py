"""Тесты однострочных комментариев //."""
from src.translator import translate

def test_comment_only():
    assert translate("// первый\n// второй") == {}

def test_trailing_comment():
    assert translate("set a = 0x1 // пояснение") == {"a": 1}

def test_between_statements():
    text = "set a = 0x1\n// пауза\nset b = 0x2"
    assert translate(text) == {"a": 1, "b": 2}

def test_inside_array():
    text = "set a = #(0x1, // первый\n0x2)"
    assert translate(text) == {"a": [1, 2]}

def test_inside_expression():
    text = "set a = @{+ 0x1 // слагаемое\n0x2}"
    assert translate(text) == {"a": 3}

def test_empty_input():
    assert translate("") == {}
