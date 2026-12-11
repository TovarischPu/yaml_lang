"""Операции константных выражений"""

from .errors import SemanticError

BINARY_ARITY = 2
MIN_ARITY = 2
ZERO = 0

def _check_arity(name, args, expected):
    """Проверяет точное число аргументов операции"""
    if len(args) != expected:
        raise SemanticError(
            f"операция {name} требует {expected} аргумента, "
            f"получено {len(args)}"
        )

def _check_numbers(name, args):
    """Проверяет, что все аргументы являются числами."""
    for arg in args:
        if not isinstance(arg, int):
            raise SemanticError(
                f"операция {name} поддерживает только числа"
            )

def op_add(args):
    """Складывает два числа или конкатенирует два массива."""
    _check_arity("+", args, BINARY_ARITY)
    left, right = args
    if isinstance(left, int) and isinstance(right, int):
        return left + right
    if isinstance(left, list) and isinstance(right, list):
        return left + right
    raise SemanticError(
        "операция + требует два числа или два массива"
    )

def op_sub(args):
    """Вычитает из первого числа второе"""
    _check_arity("-", args, BINARY_ARITY)
    _check_numbers("-", args)
    return args[0] - args[1]


def op_mod(args):
    """Вычисляет остаток по правилам Python"""
    _check_arity("mod", args, BINARY_ARITY)
    _check_numbers("mod", args)
    if args[1] == ZERO:
        raise SemanticError("mod: деление на ноль")
    return args[0] % args[1]

def op_min(args):
    """Возвращает минимум среди двух и более чисел"""
    if len(args) < MIN_ARITY:
        raise SemanticError(
            f"min требует не менее {MIN_ARITY} аргументов, "
            f"получено {len(args)}"
        )
    _check_numbers("min", args)
    return min(args)

OPERATIONS = {
    "+": op_add,
    "-": op_sub,
    "mod": op_mod,
    "min": op_min,
}

def apply_operation(name, args):
    """Применяет операцию по имени к вычисленным аргументам"""
    if name not in OPERATIONS:
        raise SemanticError(f"неизвестная операция {name!r}")
    return OPERATIONS[name](args)
