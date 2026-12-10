from __future__ import annotations

import tomllib
from pathlib import Path

import pylsuq


def test_version_matches_pyproject():
    data = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text())

    assert pylsuq.__version__ == data["project"]["version"]
