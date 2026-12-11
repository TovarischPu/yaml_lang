"""Связывает разбор вычисление констант и выдачу результата"""

from lark.exceptions import VisitError
from .parser import parse
from .transformer import ConfigTransformer

def translate(text):
    """Транслирует текст конфигурации в словарь значений"""
    tree = parse(text)
    try:
        return ConfigTransformer().transform(tree)
    except VisitError as exc:
        raise exc.orig_exc from exc
