"""Every command the package installs must exist and run."""

import importlib
import os
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
ENTRY_POINTS = re.findall(
    r"'(stonehenge-[a-z]+)=([\w.]+):(\w+)'", (ROOT / "setup.py").read_text()
)


def test_setup_declares_the_eight_commands():
    assert len(ENTRY_POINTS) == 8


@pytest.mark.parametrize("command,module,attr", ENTRY_POINTS)
def test_each_command_points_at_a_real_function(command, module, attr):
    target = getattr(importlib.import_module(module), attr, None)
    assert callable(target), f"{command} -> {module}:{attr} does not exist"


def test_importing_the_package_writes_no_files(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    importlib.reload(importlib.import_module("stonehenge"))
    assert os.listdir(tmp_path) == []


def test_run_all_runs_every_analysis_and_writes_its_reports(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    from stonehenge.run_all import ANALYSES, main

    assert len(ANALYSES) == 7
    assert main() == 0
    written = set(os.listdir(tmp_path))
    for expected in [
        "aubrey_register_report.json",
        "knowledge_decay_analysis.json",
        "isotope_network_analysis.json",
        "sacred_rod_audit.json",
        "altar_stone_test_matrix.json",
        "stonehenge_geometry.json",
        "MASTER_REPORT.json",
        "MASTER_REPORT.md",
    ]:
        assert expected in written, f"{expected} was not written"
