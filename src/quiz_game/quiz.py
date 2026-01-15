from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class Question:
    text: str
    choices: List[str]
    answer_index: int


def ask_question(q: Question) -> bool:
    print("\n" + q.text)
    for i, choice in enumerate(q.choices, start=1):
        print(f"  {i}. {choice}")

    while True:
        user_input = input("Your answer (1-4): ").strip()
        if user_input.isdigit():
            pick = int(user_input)
            if 1 <= pick <= len(q.choices):
                return (pick - 1) == q.answer_index
        print("Please type a number like 1, 2, 3, 4.")


def run_quiz(questions: List[Question]) -> int:
    score = 0

    for q in questions:
        correct = ask_question(q)
        if correct:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer: {q.choices[q.answer_index]}")

    return score
