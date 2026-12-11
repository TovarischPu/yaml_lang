"""Тесты командного интерфейса."""
import io
import pytest
from src.cli import EXIT_FAIL, EXIT_OK, main

USAGE_EXIT = 2

def run_main(monkeypatch, text, out_path):
    monkeypatch.setattr("sys.stdin", io.StringIO(text))
    return main(["-o", str(out_path)])

def test_success(tmp_path, monkeypatch):
    out = tmp_path / "out.yaml"
    code = run_main(monkeypatch, "set a = 0xFF", out)
    assert code == EXIT_OK
    assert out.read_text(encoding="utf-8") == "a: 255\n"

def test_syntax_error(tmp_path, monkeypatch, capsys):
    out = tmp_path / "out.yaml"
    code = run_main(monkeypatch, "set a = 0x", out)
    assert code == EXIT_FAIL
    err = capsys.readouterr().err
    assert "Ошибка" in err
    assert "строка" in err
    assert not out.exists()

def test_semantic_error(tmp_path, monkeypatch, capsys):
    out = tmp_path / "out.yaml"
    code = run_main(monkeypatch, "set a = @{+ x 0x1}", out)
    assert code == EXIT_FAIL
    assert "не объявлена" in capsys.readouterr().err

def test_io_error(tmp_path, monkeypatch, capsys):
    bad = tmp_path / "missing" / "out.yaml"
    code = run_main(monkeypatch, "set a = 0x1", bad)
    assert code == EXIT_FAIL
    assert "Ошибка файла" in capsys.readouterr().err

def test_missing_key(monkeypatch):
    monkeypatch.setattr("sys.stdin", io.StringIO(""))
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == USAGE_EXIT
