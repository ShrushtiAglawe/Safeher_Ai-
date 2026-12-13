import streamlit as st

from components.styles import inject_css, page_header
from components.data import PRECAUTIONS

inject_css()
page_header("📚 Safety Precautions", "Simple habits that improve everyday safety.")

tabs = st.tabs(list(PRECAUTIONS.keys()))
for tab, (category, points) in zip(tabs, PRECAUTIONS.items()):
    with tab:
        cols = st.columns(2)
        for i, p in enumerate(points):
            with cols[i % 2]:
                st.markdown(f'<div class="card"><p>✅ {p}</p></div>', unsafe_allow_html=True)
                st.write("")