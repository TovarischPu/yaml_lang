"""Исключения транслятора с позицией в исходном тексте"""


class ConfigError(Exception):
    """Базовая ошибка трансляции"""

    def __init__(self, message, line=None, column=None):
        super().__init__(message)
        self.message = message
        self.line = line
        self.column = column

    def __str__(self):
        if self.line is None:
            return self.message
        return (
            f"{self.message} "
            f"(строка {self.line}, столбец {self.column})"
        )


class TranslationSyntaxError(ConfigError):
    """Синтаксическая ошибка входного текста"""


class SemanticError(ConfigError):
    """Ошибка вычисления"""
