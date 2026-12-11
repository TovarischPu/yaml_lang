"""Тесты числовых литералов формата 0[xX][0-9a-fA-F]+."""
import pytest
from src.errors import TranslationSyntaxError
from src.translator import translate

@pytest.mark.parametrize(
    ("literal", "expected"),
    [
        ("0x0", 0),
        ("0x1F", 31),
        ("0XfF", 255),
        ("0xAbCd", 43981),
        ("0xDEADBEEF", 3735928559),
        ("0x0001", 1),
    ],
)
def test_hex_literals(literal, expected):
    assert translate(f"set a = {literal}") == {"a": expected}

@pytest.mark.parametrize(
    "literal",
    ["0x", "0xG", "10", "0b101", "-0x1", "0x1.5", "1F"],
)
def test_invalid_literals(literal):
    with pytest.raises(TranslationSyntaxError):
        translate(f"set a = {literal}")
