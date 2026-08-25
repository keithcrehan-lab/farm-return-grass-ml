"""Dataset-adapter interfaces for future source ingestion.

Phase 0 defines the `DatasetAdapter` interface only. No concrete adapter
(Montado or otherwise) is implemented here — see
`prompts/CLAUDE_PHASE_1_MASTER_PROMPT.md` for what a real MontadoAdapter
must do once Phase 1 is explicitly authorised.
"""

from .base import DatasetAdapter, NotYetImplementedAdapter

__all__ = ["DatasetAdapter", "NotYetImplementedAdapter"]
