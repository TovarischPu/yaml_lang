"""Синтаксический разбор текста"""

from pathlib import Path
from lark import Lark
from lark.exceptions import UnexpectedInput
from .errors import TranslationSyntaxError

GRAMMAR_FILE = "grammar.lark"
_parser = None

def _build_parser():
    """Создаёт парсер по файлу грамматики"""
    path = Path(__file__).with_name(GRAMMAR_FILE)
    grammar = path.read_text(encoding="utf-8")
    return Lark(grammar, parser="lalr", propagate_positions=True)


def get_parser():
    """Возвращает парсер для повторных вызовов."""
    global _parser
    if _parser is None:
        _parser = _build_parser()
    return _parser

def parse(text):
    """Разбирает текст"""
    try:
        return get_parser().parse(text)
    except UnexpectedInput as exc:
        detail = str(exc).splitlines()[0]
        message = f"синтаксическая ошибка: {detail}"
        raise TranslationSyntaxError(
            message,
            exc.line,
            exc.column,
        ) from exc
