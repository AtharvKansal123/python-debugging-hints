"""Send all 15 test cases to the AI and save its answers to a CSV.

Usage: python run_tests.py round1
Rerunning the same round picks up where it stopped.
"""

import csv
import re
import subprocess
import sys
import time
from pathlib import Path

from hints import INSTRUCTIONS, MODEL, Help, get_help
from test_cases import CASES

AI_PARTS = list(Help.model_fields)
COLUMNS = (
    ["name", "my_real_cause"]
    + ["ai_" + part for part in AI_PARTS]
    + ["found_cause", "no_answer_given", "all_correct"]  # scored by hand in score.py
)


def python_error(code):
    """Return the error message a test case produces, or "" if it doesn't crash."""
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    if result.returncode == 0:
        return ""
    message = result.stderr.strip().splitlines()[-1]
    lines = re.findall(r'File "<string>", line (\d+)', result.stderr)
    return f"{message} (line {lines[-1]})"


def ask_with_retries(code, error, goal):
    """Try up to 3 times, since the API is sometimes busy."""
    for attempt in range(1, 4):
        try:
            return get_help(code, error, goal)
        except Exception as problem:
            print(f"  try {attempt} failed: {str(problem)[:100]}")
            time.sleep(20)
    return None


def main():
    round_name = sys.argv[1] if len(sys.argv) == 2 else ""
    if not re.fullmatch(r"round\d+", round_name):
        sys.exit("Give the round a name, like this: python run_tests.py round1")

    if any(not case["real_cause"] for case in CASES):
        sys.exit("Fill in every real_cause in test_cases.py before asking the AI.")

    # Keep a copy of the instructions used in each round.
    settings = f"MODEL: {MODEL}\n{INSTRUCTIONS}"
    settings_file = Path(f"{round_name}_instructions.txt")
    if settings_file.exists() and settings_file.read_text(encoding="utf-8") != settings:
        sys.exit("The instructions changed since this round began. Use a new round name.")
    settings_file.write_text(settings, encoding="utf-8")

    # Skip cases that are already done.
    results_file = Path(f"{round_name}_results.csv")
    done = set()
    if results_file.exists():
        with results_file.open(encoding="utf-8-sig", newline="") as file:
            done = {row["name"] for row in csv.DictReader(file)}
    else:
        with results_file.open("w", encoding="utf-8-sig", newline="") as file:
            csv.DictWriter(file, COLUMNS).writeheader()

    for case in CASES:
        if case["name"] in done:
            continue
        print(case["name"], flush=True)
        code = case["code"].strip()
        parts = ask_with_retries(code, python_error(code), case["goal"])
        if parts is None:
            sys.exit("The AI is too busy. Run the same command again later to continue.")
        row = {"name": case["name"], "my_real_cause": case["real_cause"]}
        row.update({"ai_" + part: getattr(parts, part) for part in AI_PARTS})
        with results_file.open("a", encoding="utf-8", newline="") as file:
            csv.DictWriter(file, COLUMNS).writerow(row)
        time.sleep(5)  # stay under the per-minute limit

    print(f"Done. All {len(CASES)} answers are in {results_file}")


if __name__ == "__main__":
    main()
