"""Тесты массивов #( ... ) и вложенности"""
import pytest
from src.errors import TranslationSyntaxError
from src.translator import translate

@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("#(0x5)", [5]),
        ("#(0x1, 0x2, 0x3)", [1, 2, 3]),
        ("#()", []),
        ("#(#(0x1, 0x2), #(0x3), 0x4)", [[1, 2], [3], 4]),
        ("#(#(#(0x1)))", [[[1]]]),
        ("#(@{+ 0x1 0x2}, 0x3)", [3, 3]),
    ],
)
def test_arrays(text, expected):
    assert translate(f"set a = {text}") == {"a": expected}

@pytest.mark.parametrize(
    "text",
    ["#(0x1,)", "#(0x1 0x2)", "#(0x1", "(0x1)", "#(,0x1)"],
)
def test_invalid_arrays(text):
    with pytest.raises(TranslationSyntaxError):
        translate(f"set a = {text}")
