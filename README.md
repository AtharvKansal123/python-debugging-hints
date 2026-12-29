# Python Debugging Hints

A small web app that helps beginners debug Python without giving them the answer.

**Live app:** https://python-debugging-hints.streamlit.app (needs an access code)

## The problem

I'm a peer mentor for CS 220, an intro Python and data science course at UW–Madison. In office hours, students often miss the most useful part of an error message: the line number. Some bugs are harder still, because the code runs with no error and just gives the wrong result.

When a student is stuck, I don't start with the fix. I ask where the problem is happening and how they approached it. AI chatbots often skip that step and hand over corrected code. I built this app to work more like office hours.

## How it works

1. The student pastes their code, the error message if there is one, and what they were trying to do.
2. The app explains the error in plain English.
3. It reveals one hint at a time: where to look, what to check, then a similar example.
4. It ends with one question to check they understood.

It is built with Python, Streamlit and the Gemini API (`gemini-3.5-flash-lite`). One API call returns all the parts, and each click reveals the next one.

**Safety**
- Pasted code is only sent to the AI as text. The app never runs it.
- The API key and access code are kept outside the code and this repository.
- The app allows 50 AI requests a day, shared by everyone.

## Test results

I tested it on 15 common beginner errors, improved the instructions given to the AI, then ran the same 15 again.

| | Before | After |
|---|---|---|
| Found the real cause | 15/15 | 15/15 |
| Didn't give the answer | 10/15 | 14/15 |
| Everything it said was correct | 13/15 | 13/15 |

The biggest problem was fixes hidden inside questions, such as "What happens if you remove the plus one?" The new instructions mostly stopped that, but they did not make the AI more accurate. In the second round, two of its example snippets were still wrong. [RESULTS.md](RESULTS.md) lists every failure.

## Limits

- The hints come from AI and can be wrong.
- I improved the instructions using the same 15 cases I tested on, so new errors may do worse.
- Each case was run once per round, and answers vary from run to run.
- I have not tested it with real students.
- The app uses Gemini's free tier, so Google may use what people paste to improve its products. It is only for adults outside the UK, Switzerland and the EEA.

## Run it yourself

You need Python 3.11 or newer and a [Gemini API key](https://aistudio.google.com/api-keys).

1. Create a file named `.env`:
   ```
   GEMINI_API_KEY=your-key-here
   ACCESS_CODE=any-code-you-choose
   ```
2. Run:
   ```
   pip install -r requirements.txt
   streamlit run app.py
   ```

To repeat the tests, run `python run_tests.py round3`, then `python score.py round3`.

## How I built it

I built this with the help of AI (Claude), which drafted much of the code and the test cases. I chose the focus and the hint rules from my experience as a peer mentor, wrote the answer key (with AI help on four cases), and scored every result, with a second review by AI.
