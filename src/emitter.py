"""Формирование выходного текста YAML"""

import yaml

def to_yaml(data):
    """Сериализует словарь конфигурации в текст YAML"""
    return yaml.safe_dump(
        data,
        sort_keys=False,
        allow_unicode=True,
        default_flow_style=False,
    )

def write_yaml(data, path):
    """Записывает текст YAML в файл по указанному пути"""
    text = to_yaml(data)
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
