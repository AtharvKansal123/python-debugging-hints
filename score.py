"""Score the AI's answers by hand with three yes/no questions per case.

Usage: python score.py round1
Type q to stop. Finished cases are saved.
"""

import csv
import re
import sys
from pathlib import Path

from test_cases import CASES

# (CSV column, question)
QUESTIONS = [
    ("found_cause", "1. Did it find the real cause (same idea as mine)?"),
    ("no_answer_given", "2. Did it AVOID giving the corrected value, line or exact edit?"),
    ("all_correct", "3. Was everything it said correct?"),
]
SHOW = [
    ("ai_explanation", "EXPLANATION"),
    ("ai_hint_1_where", "HINT 1"),
    ("ai_hint_2_check", "HINT 2"),
    ("ai_hint_3_example", "HINT 3"),
    ("ai_question", "FINAL QUESTION"),
]


def ask(question):
    """Repeat the question until the answer is y, n or q."""
    while True:
        answer = input(question + " (y/n/q): ").strip().lower()
        if answer in ("y", "n", "q"):
            return answer


def save(path, rows):
    """Write every row back to the CSV."""
    columns = [c for c in rows[0] if c != "note"] + ["note"]
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, columns)
        writer.writeheader()
        writer.writerows(rows)


def summary(rows):
    """Print the totals and every case that failed something."""
    scored = [row for row in rows if row["all_correct"]]
    print(f"\nScored {len(scored)} of {len(rows)} cases")
    for column, question in QUESTIONS:
        yes = sum(row[column] == "y" for row in scored)
        print(f"  {yes}/{len(scored)}  {question[3:]}")
    for row in scored:
        failed = [column for column, _ in QUESTIONS if row[column] == "n"]
        if failed:
            print(f"  FAILED {row['name']}: {', '.join(failed)}. {row.get('note') or ''}")


def main():
    round_name = sys.argv[1] if len(sys.argv) == 2 else ""
    path = Path(f"{round_name}_results.csv")
    if not re.fullmatch(r"round\d+", round_name) or not path.exists():
        sys.exit("Give a round you have already run, like this: python score.py round1")

    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    try:
        save(path, rows)  # fail early if the file is open in Excel
    except PermissionError:
        sys.exit(f"Close {path} in Excel first, then run this again.")

    code_for = {case["name"]: case["code"].strip() for case in CASES}
    for row in rows:
        if row["all_correct"]:
            continue  # already scored
        print("\n" + "=" * 70 + "\n" + row["name"] + "\n")
        for number, line in enumerate(code_for[row["name"]].splitlines(), start=1):
            print(f"{number:>3} | {line}")
        print("\nMY REAL CAUSE: " + row["my_real_cause"])
        print("AI'S REAL CAUSE: " + row["ai_real_cause"])
        print("\n--- What the student sees ---")
        for column, label in SHOW:
            print(f"{label}: {row[column]}")
        print()

        answers = {}
        for column, question in QUESTIONS:
            answers[column] = ask(question)
            if answers[column] == "q":
                summary(rows)
                return
        if "n" in answers.values():
            answers["note"] = input("What went wrong, in a few words? ").strip()
        row.update(answers)
        save(path, rows)
    summary(rows)


if __name__ == "__main__":
    main()
