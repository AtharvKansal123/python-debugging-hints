"""Run the 15 test cases and show what Python prints for each.

Only the cases in test_cases.py are ever run. The web app never runs pasted code.
"""

import subprocess
import sys

from test_cases import CASES

blank = 0
for case in CASES:
    code = case["code"].strip()
    # Separate process, so one crash doesn't stop the rest.
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)

    print("=" * 60)
    print(case["name"])
    for number, line in enumerate(code.splitlines(), start=1):
        print(f"{number:>3} | {line}")
    if result.stdout:
        print("OUTPUT:", result.stdout.strip())
    if result.returncode != 0:
        print("ERROR: ", result.stderr.strip().splitlines()[-1])
    if case["real_cause"].strip():
        print("REAL CAUSE:", case["real_cause"])
    else:
        print("REAL CAUSE: (missing)")
        blank += 1

print("=" * 60)
print(f"{len(CASES)} cases, {blank} still need a real cause.")
