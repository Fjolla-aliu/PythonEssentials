from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_questions() -> list[dict[str, Any]]:

    project_root = Path(__file__).resolve().parents[2]
    questions_path = project_root / "data" / "questions.json"

    if not questions_path.exists():
        raise FileNotFoundError(f"Missing questions file: {questions_path}")

    return json.loads(questions_path.read_text(encoding="utf-8"))
