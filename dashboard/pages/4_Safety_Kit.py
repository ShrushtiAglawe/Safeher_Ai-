import streamlit as st

from components.styles import inject_css, page_header
from components.data import KIT_ITEMS, TRAVEL_REMINDERS

inject_css()
page_header("🎒 My Safety Kit", "What to carry in your bag. Tick what you have packed.")

if "custom_items" not in st.session_state:
    st.session_state.custom_items = []

done, total = 0, 0
for i, (name, purpose, guide) in enumerate(KIT_ITEMS):
    total += 1
    with st.container(border=True):
        checked = st.checkbox(f"**{name}**", key=f"kit_{i}")
        st.caption(purpose)
        st.caption(f"Responsible use: {guide}")
        done += int(checked)

st.subheader("Your own items")
with st.form("add_item", clear_on_submit=True):
    new = st.text_input("Add a custom item")
    if st.form_submit_button("Add") and new.strip():
        st.session_state.custom_items.append(new.strip())
        st.rerun()

for j, item in enumerate(st.session_state.custom_items):
    total += 1
    done += int(st.checkbox(item, key=f"custom_{j}"))

percent = int(done / total * 100) if total else 0
st.subheader(f"Completion: {percent}%")
st.progress(percent / 100)

st.subheader("Before you travel")
for j, r in enumerate(TRAVEL_REMINDERS):
    st.checkbox(r, key=f"remind_{j}")

st.caption("Progress is kept only while this page session is open. "
           "Saving to Firebase comes in Phase 5.")