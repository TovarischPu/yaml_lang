"""Вычисление констант и построение словаря конфигурации."""

from lark import Transformer, v_args

from .errors import SemanticError
from .operations import apply_operation

HEX_BASE = 16


class ConfigTransformer(Transformer):
    """Преобразует дерево разбора в итоговый словарь."""

    def __init__(self):
        super().__init__()
        self.constants = {}

    def number(self, args):
        """Переводит шестнадцатеричный литерал в число."""
        return int(str(args[0]), HEX_BASE)

    def array(self, args):
        """Собирает элементы массива в список Python."""
        return [arg for arg in args if arg is not None]

    def op(self, args):
        """Возвращает имя операции в виде строки."""
        return str(args[0])

    def name_ref(self, args):
        """Подставляет значение ранее объявленной константы."""
        token = args[0]
        name = str(token)
        if name not in self.constants:
            raise SemanticError(
                f"константа {name!r} не объявлена",
                token.line,
                token.column,
            )
        return self.constants[name]

    @v_args(meta=True)
    def expr(self, meta, args):
        """Вычисляет префиксное выражение, добавляя позицию."""
        name, values = args[0], args[1:]
        try:
            return apply_operation(name, values)
        except SemanticError as exc:
            raise SemanticError(
                exc.message,
                meta.line,
                meta.column,
            ) from exc

    def statement(self, args):
        """Обрабатывает объявление set имя = значение."""
        token = args[1]
        name = str(token)
        if name in self.constants:
            raise SemanticError(
                f"константа {name!r} уже объявлена",
                token.line,
                token.column,
            )
        self.constants[name] = args[2]
        return name

    def start(self, args):
        """Возвращает конфигурацию в порядке объявления."""
        return dict(self.constants)
