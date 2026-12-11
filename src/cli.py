"""Командный интерфейс транслятора"""
import argparse
import sys
from .emitter import write_yaml
from .errors import ConfigError
from .translator import translate

EXIT_OK = 0
EXIT_FAIL = 1

def build_arg_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="config-translator",
        description=(
            "Транслятор конфигурационного языка"
        ),
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="путь к выходному YAML-файлу",
    )
    return parser


def main(argv=None):
    """Читает транслирует и записывает"""
    args = build_arg_parser().parse_args(argv)
    text = sys.stdin.read()
    try:
        data = translate(text)
        write_yaml(data, args.output)
    except ConfigError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return EXIT_FAIL
    except OSError as exc:
        print(f"Ошибка файла: {exc}", file=sys.stderr)
        return EXIT_FAIL
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
