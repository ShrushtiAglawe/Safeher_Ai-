import pandas as pd
import streamlit as st

from components.styles import inject_css, page_header

inject_css()
page_header("🚨 Emergency Monitoring", "Events recorded in this demo session.")

history = st.session_state.get("history", [])

if history:
    rows = [{"Event": h, "Location": "Not available (demo)",
             "Delivery status": "Nothing sent (demo)"} for h in history]
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)
else:
    st.markdown('<p class="empty">No events yet. Press the SOS demo button on the Home page.</p>',
                unsafe_allow_html=True)

st.info("In the full system, each alert will show its real delivery status "
        "(sent, delivered, failed). The app will never state that police or an "
        "ambulance was dispatched unless that is confirmed.")