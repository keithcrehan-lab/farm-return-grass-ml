from __future__ import annotations

import ast

from grassml.checksums import sha256_file
from grassml.paths import incoming_dir, raw_data_dir, repo_root

_DECLARED_ZIP_SHA256 = "f445c3abb31f3375853be5cadcc73768b63aa5fec1082dbb3d73bcfbbfa8d69f"
_ZIP_NAME = "MontadoDB_v6_SOURCE_DO_NOT_MODIFY.zip"


def test_phase_0_never_created_a_raw_data_directory() -> None:
    """CLAUDE.md rule 1: never modify source files in data/raw. Phase 0
    must not even create this directory — there is nothing to freeze yet."""
    assert not raw_data_dir().exists()


def test_quarantined_zip_checksum_matches_source_readme_if_present() -> None:
    """If a future session drops the real ZIP into incoming/, its
    checksum must match the value documented in SOURCE_README.md and
    actual_source_checksums.json before anyone unpacks it. In this
    environment the ZIP is not present, which this test also records."""
    zip_path = incoming_dir() / _ZIP_NAME
    if not zip_path.exists():
        # Documented and expected in this environment — see
        # incoming/SOURCE_README.md "Phase 0 status note".
        return
    assert sha256_file(zip_path) == _DECLARED_ZIP_SHA256


def test_incoming_directory_is_gitignored_except_the_readme() -> None:
    gitignore_text = (repo_root() / ".gitignore").read_text(encoding="utf-8")
    assert "incoming/*" in gitignore_text
    assert "!incoming/SOURCE_README.md" in gitignore_text


def test_no_grassml_module_imports_zipfile_or_shutil() -> None:
    """Phase 0 ships no code path that could unpack/copy the quarantined
    archive. A future Montado adapter is expected to need these imports
    — this test only guards the Phase 0 surface."""
    src_dir = repo_root() / "src" / "grassml"
    forbidden_imports = {"zipfile", "shutil"}
    offending: list[str] = []
    for path in src_dir.rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            names: list[str] = []
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module]
            if forbidden_imports.intersection(names):
                offending.append(str(path.relative_to(repo_root())))
    assert offending == [], f"unexpected raw-data-mutation-capable imports in: {offending}"


def test_data_raw_is_gitignored() -> None:
    gitignore_text = (repo_root() / ".gitignore").read_text(encoding="utf-8")
    assert "data/raw/" in gitignore_text
