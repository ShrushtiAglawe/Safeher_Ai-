import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "ml" / "voice"))

from keyword_detector import detect, EMERGENCY_PHRASES  # noqa: E402
from components.styles import inject_css, page_header  # noqa: E402

inject_css()
page_header("🎙️ Voice Detection", "Test how emergency phrases are detected from text.")

with st.expander("Speech recognition vs keyword detection vs NLP"):
    st.markdown(
        "- **Speech recognition:** turns sound into text.\n"
        "- **Keyword detection:** checks the text for configured emergency phrases.\n"
        "- **NLP:** understands meaning and context, e.g. 'help me with homework' "
        "is not an emergency.\n\n"
        "This page tests the **keyword and context** step on typed text. "
        "Microphone speech recognition is added in Phase 8 on Android."
    )

threshold = st.slider("Detection threshold", 0.1, 1.0, 0.7, 0.05,
                      help="Higher means fewer false alarms but a higher chance of missing a real one.")
text = st.text_input("Type or paste what was said", placeholder="e.g. help me, please")

if text:
    r = detect(text, threshold)
    c1, c2, c3 = st.columns(3)
    c1.metric("Detected text", r["clean_text"] or "-")
    c2.metric("Emergency score", r["score"])
    c3.metric("Prediction", "EMERGENCY" if r["is_emergency"] else "Normal")
    if r["matched"]:
        st.write("Matched phrases:", ", ".join(r["matched"]))
    if r["safe_context"]:
        st.info("Polite-request wording was found, so the score was reduced.")
    if r["is_emergency"]:
        st.warning("In the real app this does NOT send an alert immediately. "
                   "It starts a cancellable countdown first.")

st.subheader("Quick test table")
samples = ["Help me", "save me please", "Mujhe bachao", "can you help me with my homework",
           "this is an emergency", "what is the weather today"]
rows = []
for s in samples:
    r = detect(s, threshold)
    rows.append({"Sentence": s, "Score": r["score"],
                 "Prediction": "EMERGENCY" if r["is_emergency"] else "Normal"})
st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)

st.caption("Configured phrases: " + ", ".join(EMERGENCY_PHRASES.keys()))
st.caption("Limitation: this is rule-based and covers only the listed phrases. "
           "That is why the app always asks for confirmation before alerting.")