from __future__ import annotations

from .data import load_questions
from .quiz import Question, run_quiz


def main() -> None:
    raw = load_questions()

    questions = [
        Question(
            text=item["question"],
            choices=item["choices"],
            answer_index=item["answer_index"],
        )
        for item in raw
    ]

    print("=== Simple Quiz Game ===")
    score = run_quiz(questions)

    print("\n=== Result ===")
    print(f"Score: {score}/{len(questions)}")

    percent = round((score / len(questions)) * 100) if questions else 0
    print(f"Accuracy: {percent}%")
