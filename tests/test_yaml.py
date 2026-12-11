"""Тесты генерации выходного YAML."""
import yaml
from src.emitter import to_yaml
from src.translator import translate

def test_scalar():
    assert to_yaml({"a": 255}) == "a: 255\n"

def test_order():
    text = "set b = 0x2 set a = 0x1"
    assert to_yaml(translate(text)) == "b: 2\na: 1\n"

def test_list():
    data = translate("set xs = #(0x1, 0x2)")
    assert to_yaml(data) == "xs:\n- 1\n- 2\n"

def test_nested_list():
    data = translate("set xs = #(#(0x1), 0x2)")
    assert yaml.safe_load(to_yaml(data)) == {"xs": [[1], 2]}

def test_empty_config():
    assert to_yaml(translate("")) == "{}\n"

def test_empty_array():
    assert to_yaml(translate("set xs = #()")) == "xs: []\n"