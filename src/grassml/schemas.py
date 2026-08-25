"""Runtime loading and validation of the `schemas/*.yaml` definitions.

These YAML files are the source of truth for the canonical
`measurement_event` shape and the `source_auxiliary_feature_record`
shape (`measurement_event.schema.yaml`,
`source_auxiliary_feature_record.schema.yaml`). This module turns them
into a small, dependency-light `Schema`/`SchemaField` model that can
validate a single row (a `dict`) without requiring a live pandas
DataFrame — Phase 0 has no data to validate yet, only the contract.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from .paths import schemas_dir


@dataclass(frozen=True)
class SchemaField:
    name: str
    type: str
    required: bool
    nullable: bool
    default: Any = None
    allowed: tuple[Any, ...] | None = None
    const_value: Any = None


@dataclass(frozen=True)
class Schema:
    name: str
    primary_key: str | None
    fields: Mapping[str, SchemaField]

    def validate_row(self, row: Mapping[str, Any]) -> list[str]:
        """Return a list of human-readable validation errors for `row`
        (empty list means valid). Never raises on a bad row — scientific
        rows are preserved and flagged, not silently dropped
        (CLAUDE.md rule 8)."""
        errors: list[str] = []

        for field_name, field_def in self.fields.items():
            present = field_name in row
            if field_def.required and not present:
                errors.append(f"missing required field: {field_name!r}")
                continue
            if not present:
                continue

            value = row[field_name]
            if value is None:
                if not field_def.nullable:
                    errors.append(f"field {field_name!r} is not nullable but received None")
                continue

            if field_def.allowed is not None and value not in field_def.allowed:
                errors.append(
                    f"field {field_name!r} value {value!r} is not in allowed set {field_def.allowed!r}"
                )
            if field_def.const_value is not None and value != field_def.const_value:
                errors.append(
                    f"field {field_name!r} must equal constant {field_def.const_value!r}, got {value!r}"
                )

        unknown = sorted(set(row) - set(self.fields))
        if unknown:
            errors.append(f"unexpected field(s) not present in schema: {unknown}")

        return errors


def _parse_allowed(spec: Mapping[str, Any]) -> tuple[Any, ...] | None:
    allowed = spec.get("allowed")
    if allowed is None:
        return None
    return tuple(allowed)


def load_schema(path: Path) -> Schema:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    fields: dict[str, SchemaField] = {}
    for name, spec in raw["fields"].items():
        fields[name] = SchemaField(
            name=name,
            type=spec.get("type", "string"),
            required=bool(spec.get("required", False)),
            nullable=bool(spec.get("nullable", True)),
            default=spec.get("default"),
            allowed=_parse_allowed(spec),
            const_value=spec.get("value"),
        )
    return Schema(
        name=raw.get("schema", Path(path).stem),
        primary_key=raw.get("primary_key"),
        fields=fields,
    )


def load_measurement_event_schema() -> Schema:
    return load_schema(schemas_dir() / "measurement_event.schema.yaml")


def load_source_auxiliary_feature_record_schema() -> Schema:
    return load_schema(schemas_dir() / "source_auxiliary_feature_record.schema.yaml")
