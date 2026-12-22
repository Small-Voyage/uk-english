import io

from uk_english.__main__ import main


def test_check_reports_and_fails(tmp_path, capsys):
    path = tmp_path / "a.md"
    path.write_text("Fine.\nThe color gray.\n")
    assert main([str(path)]) == 1
    assert capsys.readouterr().out == f"{path}:2:5: color -> colour\n{path}:2:11: gray -> grey\n"
    assert main([str(path), "--ignore", "color", "--ignore", "gray"]) == 0


def test_write_keeps_line_endings(tmp_path):
    path = tmp_path / "a.md"
    path.write_bytes("The color — é\r\n".encode())
    assert main(["--write", str(path)]) == 0
    assert path.read_bytes() == "The colour — é\r\n".encode()
    assert main([str(path)]) == 0


def test_unreadable_file(tmp_path, capsys):
    path = tmp_path / "a.bin"
    path.write_bytes(b"\xff\xfe")
    assert main([str(path), str(tmp_path / "missing")]) == 2
    assert capsys.readouterr().err.count("\n") == 2


def test_stdin(monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO("a vacation in color"))
    assert main(["--contextual"]) == 0
    assert capsys.readouterr().out == "a holiday in colour"
