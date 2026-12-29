# Test results: before and after

| | Round 1 | Round 2 |
|---|---|---|
| Found the real cause | 15/15 | 15/15 |
| Didn't give the answer | 10/15 | 14/15 |
| Everything it said was correct | 13/15 | 13/15 |

## What failed in round 1

- **4. Loop goes past the end** (failed: Didn't give the answer; Everything it said was correct). Hint 2 hides the fix in a question: remove the plus one
- **6. Adding text to a number** (failed: Didn't give the answer). Explanation states the fix: change the number into text
- **9. Function prints instead of returning** (failed: Didn't give the answer). Hint 2 points straight at the missing return keyword
- **11. Saving the result of append** (failed: Everything it said was correct). Hint 3 example code is garbled
- **14. Numbers stored as text (pandas, silent)** (failed: Didn't give the answer). Explanation states the fix: change the data type to numbers
- **15. Sorted result never saved (pandas, silent)** (failed: Didn't give the answer). Hint 2 hides the fix in a question: assign the result back to df

## What failed in round 2

- **1. Typo in a variable name** (failed: Everything it said was correct). Hint 3 says working code crashes
- **7. Text that isn't a number** (failed: Didn't give the answer). Final question gives away the fix: skip the bad items
- **13. 'and' in a filter (pandas)** (failed: Everything it said was correct). Hint 3 crashes for a different reason than it claims

## How it was scored

- I scored every answer by hand, then reviewed the scores a second time with help from AI (Claude). That review changed 7 scores in round 1 and 3 in round 2. My first scores were 15, 12 and 14 out of 15 in round 1, and 15, 15 and 15 in round 2.
- The example code in hint 3 was run in both rounds, to check that it does what the AI says.
- Repeating a fix that Python's own error message already gives does not count as giving away the answer.

## Limits

- The instructions were improved using the same 15 cases, so new errors may do worse.
- Each case was run once per round, and AI answers vary from run to run.
- The cases are short and were written for this test. They are not real student code.
