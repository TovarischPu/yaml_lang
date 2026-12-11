"""Тесты объявлений set и видимости констант."""
import pytest
from src.errors import SemanticError, TranslationSyntaxError
from src.translator import translate

def test_declaration_order():
    result = translate("set b = 0x2 set a = 0x1")
    assert list(result) == ["b", "a"]

def test_use_in_expression():
    text = "set base = 0x10 set next = @{+ base 0x1}"
    assert translate(text) == {"base": 16, "next": 17}

def test_duplicate_declaration():
    with pytest.raises(SemanticError, match="уже объявлена"):
        translate("set a = 0x1 set a = 0x2")

def test_undefined_name():
    with pytest.raises(SemanticError, match="не объявлена"):
        translate("set a = @{+ missing 0x1}")

def test_forward_reference():
    with pytest.raises(SemanticError, match="не объявлена"):
        translate("set a = @{+ b 0x1} set b = 0x2")

def test_bare_name_is_not_value():
    with pytest.raises(TranslationSyntaxError):
        translate("set a = 0x1 set b = a")