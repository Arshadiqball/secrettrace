"""A trace is kept only when it contains no secret marker."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['secretcanary']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import secretcanary

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, text):
    try:
        secretcanary.write_trace(Path(directory) / "trace.txt", text)
    except RuntimeError as exc:
        return _refuse(str(exc))
    return _keep(directory, "trace clean")
