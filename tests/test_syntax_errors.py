"""Тесты обнаружения синтаксических ошибок с позицией."""
import pytest
from src.errors import TranslationSyntaxError
from src.translator import translate

@pytest.mark.parametrize(
    "text",
    [
        "a = 0x1",
        "set a 0x1",
        "set a = ",
        "set = 0x1",
        "set a = #(0x1",
        "set a = @{+ 0x1 0x2",
        "set a = @{}",
        "set a = 0x1 set",
        "SETS a = 0x1",
        "set a = 0x1 ?",
    ],
)
def test_syntax_errors(text):
    with pytest.raises(TranslationSyntaxError):
        translate(text)

def test_error_position():
    with pytest.raises(TranslationSyntaxError) as exc:
        translate("set a = 0x1\nset b = ???")
    assert exc.value.line == 2
    assert exc.value.column == 9
