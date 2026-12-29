"""Streamlit page: takes a student's code and error, reveals hints one click at a time."""

import hmac
import os
from datetime import date
from threading import Lock

import streamlit as st

from hints import get_help

DAILY_LIMIT = 50  # AI requests per day, shared by everyone

# (button label, heading, Help field)
STEPS = [
    ("", "What the Error Means", "explanation"),
    ("Show Hint 1", "Hint 1: Where to Look", "hint_1_where"),
    ("Show Hint 2", "Hint 2: What to Check", "hint_2_check"),
    ("Show Hint 3", "Hint 3: A Similar Example", "hint_3_example"),
    ("Show the Final Question", "Check Yourself", "question"),
]


@st.cache_resource
def daily_counter():
    """One counter shared by all visitors. It resets if the app restarts."""
    return {"day": None, "used": 0, "lock": Lock()}


def use_one_request():
    """Count one request. Returns False once today's limit is reached."""
    counter = daily_counter()
    with counter["lock"]:
        if counter["day"] != date.today():
            counter["day"] = date.today()
            counter["used"] = 0
        if counter["used"] >= DAILY_LIMIT:
            return False
        counter["used"] += 1
        return True


def check_access():
    """Stop the page here until the visitor enters the access code."""
    if st.session_state.get("allowed"):
        return
    expected = os.environ.get("ACCESS_CODE", "")
    if not expected:
        st.error("This app isn't set up yet: ACCESS_CODE is missing.")
        st.stop()
    with st.form("access"):
        entered = st.text_input("Access Code", type="password")
        confirmed = st.checkbox(
            "I am 18 or older, and I'm not in the UK, Switzerland or the European Economic Area."
        )
        submitted = st.form_submit_button("Enter")
    if submitted:
        if not confirmed:
            st.warning("Please confirm the statement above to continue.")
        elif hmac.compare_digest(entered.strip().encode(), expected.strip().encode()):
            st.session_state.allowed = True
            st.rerun()
        else:
            st.error("That code isn't right.")
    st.stop()


st.set_page_config(page_title="Python Debugging Hints")
st.title("Python Debugging Hints")
st.write("Stuck on an error? Get one hint at a time. You'll still find the fix yourself.")
st.caption(
    "Don't paste private information or graded work you aren't allowed to share. "
    "Your text is sent to Google's Gemini, and Google may use it to improve its products. "
    "Your code is never run. Hints come from AI and can be wrong."
)

check_access()

# The form keeps typing from triggering an API call.
with st.form("student_input"):
    code = st.text_area("Your Code", height=200, max_chars=4000)
    error = st.text_area("Error Message (leave empty if there isn't one)", max_chars=2000)
    goal = st.text_input(
        "What were you trying to do, and how did you approach it?", max_chars=500
    )
    submitted = st.form_submit_button("Help Me Debug")

if submitted:
    st.session_state.pop("parts", None)  # clear old hints
    if not code.strip() or not goal.strip():
        st.warning("Please fill in your code and what you were trying to do.")
    elif not use_one_request():
        st.warning("The app has reached its limit for today. Please come back tomorrow.")
    else:
        try:
            with st.spinner("Reading your code..."):
                st.session_state.parts = get_help(code, error, goal)
            st.session_state.shown = 1
        except Exception as problem:
            print("Gemini error:", problem)  # server log only
            st.error("The AI is busy or unavailable. Please try again in a minute.")

if "parts" in st.session_state:
    shown = st.session_state.shown
    for _, heading, part in STEPS[:shown]:
        st.subheader(heading)
        text = getattr(st.session_state.parts, part)
        if part == "hint_3_example":
            st.code(text, language=None, wrap_lines=True)  # keep indentation
        else:
            st.write(text)

    if shown < len(STEPS):
        if st.button(STEPS[shown][0]):
            st.session_state.shown += 1
            st.rerun()
