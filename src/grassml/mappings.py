"""Runtime loading of the `mappings/montado_*.yaml` files.

Phase 0 only loads and exposes these as data — no transformation runs
against real MontadoDB rows until Phase 1 is authorised.
"""

from __future__ import annotations

from typing import Any

import yaml

from .paths import mappings_dir


def load_mapping(filename: str) -> dict[str, Any]:
    path = mappings_dir() / filename
    if not path.exists():
        raise FileNotFoundError(f"mapping file not found: {path}")
    result = yaml.safe_load(path.read_text(encoding="utf-8"))
    return dict(result)


def load_experimental_mapping() -> dict[str, Any]:
    return load_mapping("montado_experimental_mapping.yaml")


def load_weather_mapping() -> dict[str, Any]:
    return load_mapping("montado_weather_mapping.yaml")


def load_sentinel2_mapping() -> dict[str, Any]:
    return load_mapping("montado_sentinel2_mapping.yaml")
