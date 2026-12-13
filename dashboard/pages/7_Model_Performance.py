import json
from pathlib import Path

import pandas as pd
import streamlit as st

from components.styles import inject_css, page_header

ROOT = Path(__file__).resolve().parents[2]
METRICS = ROOT / "ml" / "models" / "metrics.json"

inject_css()
page_header("📊 Model Performance", "Real results from the trained models.")

if not METRICS.exists():
    st.warning("No results yet. Metrics appear here after the ML models are trained "
               "and evaluated in Phase 9. Nothing on this page is invented.")
    st.stop()

data = json.loads(METRICS.read_text())
rows = [{"Model": name, "Accuracy": m.get("accuracy"), "Precision": m.get("precision"),
         "Recall": m.get("recall"), "F1": m.get("f1"),
         "False positive rate": m.get("fpr")} for name, m in data.items()]
df = pd.DataFrame(rows).set_index("Model")

st.subheader("Comparison")
st.dataframe(df, use_container_width=True)
st.bar_chart(df[["Precision", "Recall", "F1", "False positive rate"]])

st.subheader("Confusion matrices")
for name, m in data.items():
    if "confusion_matrix" in m:
        st.markdown(f"**{name}**")
        st.dataframe(pd.DataFrame(m["confusion_matrix"],
                                  index=["Actual normal", "Actual unusual"],
                                  columns=["Predicted normal", "Predicted unusual"]))