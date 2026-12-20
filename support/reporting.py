"""Запись report.json для импорта в QA полигон.

Формат соответствует экрану «Автотесты» QA полигона:
список объектов {case_id, status, comment}.
"""

from __future__ import annotations

import json
from pathlib import Path

from .config import ROOT

_REPORT_PATH = ROOT / "reports" / "report.json"
_RESULTS: dict[str, dict[str, str]] = {}


def record_case_result(case_id: str, status: str, comment: str) -> None:
    _RESULTS[str(case_id)] = {
        "case_id": str(case_id),
        "status": status,
        "comment": comment,
    }


def write_report(path: Path | None = None) -> Path:
    target = Path(path or _REPORT_PATH)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = list(_RESULTS.values())
    target.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return target


def clear_results() -> None:
    _RESULTS.clear()
