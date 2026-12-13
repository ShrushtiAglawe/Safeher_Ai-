import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

from components.styles import inject_css, page_header

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "ml" / "src"))

from build_features import window_features  # noqa: E402
from explore_har import ACTIVITIES, SIGNALS  # noqa: E402

MODEL_PATH = ROOT / "ml" / "models" / "motion_model.pkl"
FEATURES_PATH = ROOT / "ml" / "data" / "processed" / "features.npz"
WINDOW = 128  # readings per window (about 2.56 s at 50 Hz)

inject_css()
page_header("📈 ML Activity Detection",
            "Check movement data for unusual activity using the trained model.")

if not MODEL_PATH.exists():
    st.warning("No trained model found. Train it first (Phase 9).")
    st.stop()


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_test_features():
    d = np.load(FEATURES_PATH)
    return d["F_test"], d["y_test"]


@st.cache_data
def sample_csv():
    """A small demo file: 2 sitting, 2 walking, 3 walking-downstairs windows."""
    from explore_har import load_split
    X, y = load_split("test")
    parts = []
    for code, n in [(4, 2), (1, 2), (3, 3)]:
        idx = np.where(y == code)[0][:n]
        parts.append(X[idx].reshape(-1, 6))
    return pd.DataFrame(np.vstack(parts), columns=SIGNALS).to_csv(index=False)


def predict(features):
    bundle = load_model()
    scaled = bundle["scaler"].transform(features)
    flagged = bundle["model"].predict(scaled) == -1
    score = -bundle["model"].decision_function(scaled)  # higher = more unusual
    return flagged, score


def longest_run(flags):
    best = cur = 0
    for f in flags:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best


st.success("Trained model loaded (One-Class SVM).")
st.info("Unusual movement alone is never treated as proof of danger. "
        "It is one signal, and the user is always asked to confirm.")

tab1, tab2 = st.tabs(["Try a dataset window", "Upload sensor CSV"])

# ---------------- Tab 1: pick a window from the test set ----------------
with tab1:
    F_test, y_test = load_test_features()
    names = {v: k for k, v in ACTIVITIES.items()}
    choice = st.selectbox("Activity in the dataset", list(names.keys()))
    idx_all = np.where(y_test == names[choice])[0]
    n = st.slider("Window number", 1, len(idx_all), 1)
    f = F_test[idx_all[n - 1]].reshape(1, -1)
    flagged, score = predict(f)

    c1, c2, c3 = st.columns(3)
    c1.metric("Actual activity", choice)
    c2.metric("Anomaly score", f"{score[0]:.2f}")
    c3.metric("Prediction", "UNUSUAL" if flagged[0] else "Normal")
    st.caption("The model was trained on walking, sitting, standing and laying. "
               "Stairs were never seen in training, so they are the 'unusual' test case. "
               "Score above 0 means unusual.")

# ---------------- Tab 2: upload raw sensor data ----------------
with tab2:
    st.markdown(
        "Upload a CSV with **6 columns** in this order: accelerometer x, y, z, "
        "then gyroscope x, y, z. It needs at least 128 rows (one window)."
    )
    st.caption("Units must match the training data: acceleration in **g** "
               "(Android gives m/s², so divide by 9.81), gyroscope in rad/s, "
               "recorded at about 50 readings per second.")
    st.download_button("Download a sample CSV", sample_csv(), "sample_sensor_data.csv",
                       "text/csv")

    need = st.slider("Unusual windows in a row before asking 'Are you okay?'", 1, 5, 3)
    file = st.file_uploader("Upload sensor data (CSV)", type="csv")

    if file:
        df = pd.read_csv(file)
        arr = df.select_dtypes("number").to_numpy()
        if arr.shape[1] < 6 or arr.shape[0] < WINDOW:
            st.error("Need at least 6 numeric columns and 128 rows.")
        else:
            arr = arr[:, :6]
            n_win = arr.shape[0] // WINDOW
            X = arr[: n_win * WINDOW].reshape(n_win, WINDOW, 6)
            flagged, score = predict(window_features(X))

            result = pd.DataFrame({
                "Window": np.arange(1, n_win + 1),
                "Anomaly score": score.round(2),
                "Prediction": np.where(flagged, "UNUSUAL", "Normal"),
            })
            st.dataframe(result, hide_index=True, use_container_width=True)
            st.line_chart(result.set_index("Window")["Anomaly score"])

            run = longest_run(flagged)
            st.write(f"Windows: {n_win}, flagged unusual: {int(flagged.sum())}, "
                     f"longest run in a row: {run}")
            if run >= need:
                st.warning("Rule met: the app would now ask the user "
                           "'Are you okay?' and wait for a reply. No alert is sent by itself.")
            else:
                st.success("Rule not met: no question is shown to the user.")