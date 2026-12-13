import streamlit as st

from components.styles import inject_css, page_header
from components.data import EMERGENCY_NUMBERS

inject_css()
page_header("📞 Emergency Numbers (India)", "Tap a number on your phone to call.")

cards = (
    '<div class="num-card num-main"><div class="n">112</div>'
    '<div class="s">National Emergency Number</div>'
    '<div class="p">Police, fire and ambulance. Call this first in any emergency.</div>'
    '<a href="tel:112">Call 112</a></div>'
)
for n, name, purpose in EMERGENCY_NUMBERS:
    cards += (f'<div class="num-card"><div class="n">{n}</div><div class="s">{name}</div>'
              f'<div class="p">{purpose}</div><a href="tel:{n}">Call {n}</a></div>')
st.markdown(f'<div class="num-grid">{cards}</div>', unsafe_allow_html=True)

st.subheader("Calling instructions")
st.markdown(
    "1. Stay as calm as you can and speak clearly.\n"
    "2. Say what happened and where you are (landmark, area, city).\n"
    "3. Answer the operator's questions and do not hang up until told to.\n"
    "4. If you cannot speak, stay on the line if it is safe to do so."
)
st.caption("Availability of some numbers varies by state. Call links work on phones, "
           "not on most laptops.")