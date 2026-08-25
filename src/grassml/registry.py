"""Runtime loading of `configs/data_registry.yaml` and per-dataset configs.

`configs/data_registry.yaml` is the machine-readable dataset registry
required by `scientific/PHASE_GATES.md`'s Phase 0 exit gate.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from .paths import configs_dir
from .rights import RightsClass


@dataclass(frozen=True)
class DatasetRegistration:
    dataset_id: str
    role: str
    rights_class: RightsClass
    raw: Mapping[str, Any]

    @property
    def dataset_licence(self) -> str | None:
        rights = self.raw.get("rights", {})
        return rights.get("dataset_licence")


def load_data_registry(path: Path | None = None) -> dict[str, DatasetRegistration]:
    path = path or (configs_dir() / "data_registry.yaml")
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    out: dict[str, DatasetRegistration] = {}
    for dataset_id, spec in raw["datasets"].items():
        rights_spec = spec.get("rights", {})
        rights_class = RightsClass(rights_spec["rights_class"])
        out[dataset_id] = DatasetRegistration(
            dataset_id=dataset_id,
            role=spec.get("role", "unknown"),
            rights_class=rights_class,
            raw=spec,
        )
    return out


def load_montado_v6_config(path: Path | None = None) -> dict[str, Any]:
    path = path or (configs_dir() / "datasets" / "montado_v6.yaml")
    result = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return dict(result)
