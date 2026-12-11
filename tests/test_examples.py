"""Проверка примеров из разных предметных областей."""
from pathlib import Path
import pytest
from src.translator import translate

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

@pytest.mark.parametrize(
    "filename",
    ["server.conf", "graphics.conf", "game.conf"],
)
def test_examples(filename):
    path = EXAMPLES / filename
    text = path.read_text(encoding="utf-8")
    result = translate(text)
    assert result