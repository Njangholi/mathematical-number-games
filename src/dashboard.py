"""Streamlit dashboard for number games."""

import sys
import time
from pathlib import Path

import streamlit as st

from games import (
    is_abundant_number,
    is_automorphic_number,
    is_deficient_number,
    is_disarium_number,
    is_duck_number,
    is_evil_number,
    is_happy_number,
    is_harshad_number,
    is_kaprekar_number,
    is_palindrome_number,
    is_perfect_number,
    is_smith_number,
)

# Set page configuration
st.set_page_config(
    page_title="Mathematical Number Games", page_icon="🎲", layout="centered"
)


# Add scroll to top function
def scroll_to_top():
    """Scroll to the top of the Streamlit app."""
    js = """
        <script>
            document.addEventListener("DOMContentLoaded", function() {
                window.scrollTo({top: 0, left: 0, behavior: "instant"});
            });
            window.scrollTo({top: 0, left: 0, behavior: "instant"});
        </script>
    """
    st.markdown(js, unsafe_allow_html=True)


# ---------- Load CSS ----------
# Add the src directory to sys.path for module imports
sys.path.append(str(Path(__file__).resolve().parent))


def load_css(file_name: str):
    """
    Load a CSS file and apply its styles to the Streamlit app.

    Parameters
    ----------
    file_name : str
        Path to the CSS file to load.
    """
    css_path = Path(file_name)
    if css_path.exists():
        with open(css_path, encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        st.warning(f"⚠️ CSS file not found: {file_name}")


# Load the CSS file
load_css("styles/main.css")
# ------------------- Streamlit App ------------------------------------
# --- Data definitions  ---
# --- Game Functions Mapping ---
GAMES = {
    "Happy Number": is_happy_number,
    "Perfect Number": is_perfect_number,
    "Harshad Number": is_harshad_number,
    "Automorphic Number": is_automorphic_number,
    "Kaprekar Number": is_kaprekar_number,
    "Disarium Number": is_disarium_number,
    "Evil Number": is_evil_number,
    "Duck Number": is_duck_number,
    "Smith Number": is_smith_number,
    "Abundant Number": is_abundant_number,
    "Deficient Number": is_deficient_number,
    "Palindrome Number": is_palindrome_number,
}

HINTS = {
    "Happy Number": (
        "A positive integer that, when replaced by the sum of the squares "
        "of its digits and this process is repeated, eventually reaches 1. "
        "e.g. 19 is happy: 1²+9²=82 → 8²+2²=68 → ... → 1"
    ),
    "Perfect Number": (
        "A positive integer that is equal to the sum of its proper positive "
        "divisors, excluding itself. e.g. 6 is perfect: 1+2+3=6."
    ),
    "Harshad Number": "A number divisible by the sum of its digits. e.g. 18 (1+8=9, 18%9==0).",
    "Automorphic Number": "Ends with its square. e.g. 625 → 625² = 390625 (ends with 625).",
    "Kaprekar Number": """Square the number, split the representation, sum the halves to get
        the original. e.g. 45.""",
    "Disarium Number": """Sum of digits powered by their positions equals the number. 
        e.g. 135 → 1¹+3²+5³=135.""",
    "Evil Number": "Binary representation contains an even number of 1s. e.g. 9 -> 1001 (two 1s).",
    "Duck Number": "Contains at least one zero digit but does not start with zero. e.g. 120.",
    "Smith Number": """A composite number where the sum of its digits equals the sum of digits
        of its prime factors.""",
    "Abundant Number": "Sum of proper divisors exceeds the number. e.g. 12 -> 1+2+3+4+6=16.",
    "Deficient Number": "Sum of proper divisors is less than the number. e.g. 15 -> 1+3+5=9.",
    "Palindrome Number": "Reads the same forwards and backwards. e.g. 1221, 808.",
}

INPUT_RULES = {
    "Happy Number": "Input can be any positive integer.",
    "Perfect Number": "Any positive integer > 1.",
    "Harshad Number": "Any positive integer.",
    "Automorphic Number": "Works best with small positive integers.",
    "Kaprekar Number": "Recommended, positive integer with at least 2 digits.",
    "Disarium Number": "Any positive integer.",
    "Evil Number": "Any non-negative integer (including 0).",
    "Duck Number": "At least one zero in digits, but must not start with zero.",
    "Smith Number": "Only meaningful for composite positive integers (not primes).",
    "Abundant Number": "Positive integer > 1.",
    "Deficient Number": "Positive integer > 1.",
    "Palindrome Number": "Any positive integer.",
}

EXAMPLES = {
    "Happy Number": "Try= 19, 7, 82",
    "Perfect Number": "Try= 6, 28, 496",
    "Harshad Number": "Try= 18, 21, 1729",
    "Automorphic Number": "Try= 5, 6, 25, 76, 625",
    "Kaprekar Number": "Try= 9, 45, 55",
    "Disarium Number": "Try= 135, 175",
    "Evil Number": "Try= 9, 3, 5",
    "Duck Number": "Try= 102, 120, 1005",
    "Smith Number": "Try= 4, 22, 27, 58",
    "Abundant Number": "Try= 12, 18, 20",
    "Deficient Number": "Try= 8, 14, 15",
    "Palindrome Number": "Try= 121, 1221, 1331",
}

# --- Flash-card selection: 4 per row, rectangular glassmorphism cards ---
if "choice" not in st.session_state:
    # --- Initial game selection view ---
    st.markdown("<div class='title'>Choose a Game</div>", unsafe_allow_html=True)
    # List of games
    games = list(GAMES.keys())
    # Display games in a grid of buttons
    for r in range(0, len(games), 4):
        cols = st.columns(4)
        for i, game in enumerate(games[r : r + 4]):
            with cols[i]:
                if st.button(game):
                    st.session_state.choice = game
                    scroll_to_top()
                    time.sleep(0.01)
                    st.rerun()
    st.stop()

choice = st.session_state.get("choice")
# --- Focused game view (after selection) ---
with st.container(key="center"):
    with st.container(key="glass-container"):
        with st.container(key="glass-sections"):
            # left section for input
            with st.container(key="glass-section-left"):
                st.markdown("<h1>Enter your number</h1>", unsafe_allow_html=True)
                # set min_value depending on choice
                min_val: int = 0 if choice == "Evil Number" else 1
                num = st.number_input(
                    "Number", value=78, key="input-number", min_value=min_val
                )
                if st.button(
                    ":grey_question: Check",
                    key="glass-button",
                    help="Check if the number satisfies the property",
                ):
                    func = GAMES[choice]
                    try:
                        n = int(num)
                        valid = func(n)
                        if valid:
                            st.markdown(
                                f"<div class='result-true'>✅ {n} \
                                        <strong>is</strong> a {choice}.</div>",
                                unsafe_allow_html=True,
                            )
                        else:
                            st.markdown(
                                f"<div class='result-false'>❌ {n} \
                                <strong>is NOT</strong> a {choice}.</div>",
                                unsafe_allow_html=True,
                            )
                    except Exception as e:  # pylint: disable=broad-exception-caught
                        st.error(f"Error: {e}")
            # right section for hints and descriptions
            with st.container(key="glass-section-right"):
                st.markdown(
                    f"""
                            <h1 style='font-size:30px'>{choice}</h1>
                            <div class='muted'>{HINTS[choice]}</div>
                            <div class='hint'><strong>Input rule:</strong> 
                            {INPUT_RULES[choice]}
                            </div>
                            <div class='muted'><strong>Suggestions:</strong> 
                            {EXAMPLES[choice]}
                            </div>
                            """,
                    unsafe_allow_html=True,
                )

        st.markdown("<h1>Status</h1>", unsafe_allow_html=True)
        st.markdown(
            "<div class='muted' style='color: white'>Try different \
            numbers — examples are shown above. Results are deterministic and \
                instant.</div>",
            unsafe_allow_html=True,
        )
        if st.button(
            ":leftwards_arrow_with_hook: Back to Games",
            key="glass button",
            help="Return to card selection",
        ):
            st.session_state.pop("choice", None)
            scroll_to_top()
            time.sleep(0.01)
            st.rerun()
