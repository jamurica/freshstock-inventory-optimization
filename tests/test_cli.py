import sys

import pytest

import run
from analysis import visualizations


@pytest.mark.parametrize("custom_paths", [False, True])
def test_plots_dispatches_to_visualizations(monkeypatch, tmp_path, custom_paths):
    runs_dir = tmp_path / "results" / "runs"
    paths = (runs_dir / "full", runs_dir / "sensitivity", runs_dir / "plots")
    args = ["run.py", "--mode", "plots"]
    if custom_paths:
        paths = tuple(tmp_path / name for name in ("base", "variants", "rendered"))
        args.extend(str(value) for pair in zip(
            ("--full-dir", "--sensitivity-dir", "--output-dir"), paths
        ) for value in pair)
    monkeypatch.setattr(run, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", args)
    received = []
    monkeypatch.setattr(visualizations, "generate_plots", lambda *args: received.append(args))
    assert run.main() == 0
    assert received == [paths]


def test_plots_rejects_existing_destination(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(sys, "argv", ["run.py", "--mode", "plots", "--output-dir", str(tmp_path)])
    with pytest.raises(SystemExit) as error:
        run.main()
    assert error.value.code == 1
    assert "Katalog docelowy już istnieje" in capsys.readouterr().err


def test_plots_reports_missing_inputs_without_writing(monkeypatch, tmp_path, capsys):
    output = tmp_path / "plots"
    monkeypatch.setattr(run, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["run.py", "--mode", "plots", "--output-dir", str(output)])
    with pytest.raises(SystemExit) as error:
        run.main()
    assert error.value.code == 1
    assert "manifest.json" in capsys.readouterr().err
    assert not output.exists()
