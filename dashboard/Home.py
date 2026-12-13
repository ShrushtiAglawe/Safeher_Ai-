import streamlit as st

st.set_page_config(page_title="SafeHer AI", page_icon="🛡️", layout="wide")

# ---------------------------------------------------------------
# STYLING (works in both light and dark themes)
# ---------------------------------------------------------------
st.markdown(
    """
<style>
.hero {
    background: linear-gradient(135deg, #8E3FC4 0%, #C86DD7 55%, #F06292 100%);
    border-radius: 20px;
    padding: 28px 32px;
    color: white;
    margin-bottom: 18px;
}
.hero h1 { color: white; margin: 0 0 6px 0; font-size: 2.2rem; }
.hero p  { color: rgba(255,255,255,0.92); margin: 0; font-size: 1.05rem; }

.card {
    border: 1px solid rgba(183,110,201,0.40);
    background: rgba(183,110,201,0.10);
    border-radius: 16px;
    padding: 16px 18px;
    height: 100%;
}
.card h4 { margin: 0 0 6px 0; font-size: 1rem; }
.card p  { margin: 0; font-size: 0.9rem; opacity: 0.85; }
.label   { font-size: 0.75rem; opacity: 0.7; text-transform: uppercase; letter-spacing: 0.06em; }
.value   { font-size: 1.15rem; font-weight: 700; margin-top: 4px; }

.dot { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:8px; }
.dot-green  { background:#22C55E; }
.dot-orange { background:#F59E0B; }
.dot-gray   { background:#9CA3AF; }

.sos-wrap { text-align:center; padding: 10px 0 4px 0; }
.st-key-sos button {
    background: radial-gradient(circle at 30% 30%, #FF5A5A, #D32F2F);
    color: white;
    border: none;
    border-radius: 50%;
    width: 190px;
    height: 190px;
    font-size: 2.2rem;
    font-weight: 800;
    box-shadow: 0 0 0 10px rgba(211,47,47,0.18), 0 0 0 22px rgba(211,47,47,0.08);
}
.st-key-sos button:hover { background: radial-gradient(circle at 30% 30%, #FF7878, #E53935); color: white; }

.num-grid { display:grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 14px; }
.num-card {
    border: 1px solid rgba(183,110,201,0.40);
    background: rgba(183,110,201,0.10);
    border-radius: 16px;
    padding: 14px 16px;
}
.num-card .n { font-size: 1.7rem; font-weight: 800; }
.num-card .s { font-weight: 600; }
.num-card .p { font-size: 0.85rem; opacity: 0.8; margin-bottom: 8px; }
.num-card a  {
    display:inline-block; text-decoration:none; font-weight:600;
    padding: 6px 14px; border-radius: 999px;
    background: #B76EC9; color: white !important;
}
.num-main { border: 2px solid #D32F2F; background: rgba(211,47,47,0.10); }
.num-main a { background: #D32F2F; }
.empty { opacity: 0.7; font-style: italic; }
</style>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# SESSION STATE (remembers things between button clicks)
# ---------------------------------------------------------------
if "sos_active" not in st.session_state:
    st.session_state.sos_active = False
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🛡️ SafeHer AI")
    st.caption("Women's safety and preparedness system")
    st.info("In a real emergency, call **112**.")

# ---------------------------------------------------------------
# HERO BANNER
# ---------------------------------------------------------------
st.markdown(
    """
<div class="hero">
<h1>🛡️ Welcome to SafeHer AI</h1>
<p>Your intelligent safety companion: quick SOS, trusted contacts, emergency numbers and safety guidance.</p>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------
# SOS + STATUS
# ---------------------------------------------------------------
left, right = st.columns([1, 2], gap="large")

with left:
    st.markdown('<div class="sos-wrap">', unsafe_allow_html=True)
    if st.button("SOS", key="sos"):
        st.session_state.sos_active = True
        st.session_state.history.insert(0, "SOS demo started (nothing was sent)")
    st.markdown("</div>", unsafe_allow_html=True)
    st.caption("Press the red button in an emergency. A cancel option appears first.")

with right:
    s1, s2 = st.columns(2)
    s3, s4 = st.columns(2)
    with s1:
        st.markdown(
            '<div class="card"><div class="label">Safety status</div>'
            '<div class="value"><span class="dot dot-green"></span>Normal (demo)</div></div>',
            unsafe_allow_html=True,
        )
    with s2:
        st.markdown(
            '<div class="card"><div class="label">AI protection</div>'
            '<div class="value"><span class="dot dot-gray"></span>Not connected yet</div></div>',
            unsafe_allow_html=True,
        )
    with s3:
        st.markdown(
            '<div class="card"><div class="label">Live location</div>'
            '<div class="value"><span class="dot dot-gray"></span>Not shared</div></div>',
            unsafe_allow_html=True,
        )
    with s4:
        st.markdown(
            '<div class="card"><div class="label">Trusted contacts</div>'
            '<div class="value"><span class="dot dot-orange"></span>0 added</div></div>',
            unsafe_allow_html=True,
        )

# ---------------------------------------------------------------
# SOS DEMO PANEL
# ---------------------------------------------------------------
if st.session_state.sos_active:
    with st.container(border=True):
        st.error("🚨 SOS demo mode: NO alert has been sent.")
        st.markdown(
            "In the real Android app, this is what would happen:\n"
            "1. A countdown starts, so accidental presses can be cancelled.\n"
            "2. Your GPS location is captured.\n"
            "3. An SMS with a Google Maps link goes to your trusted contacts.\n"
            "4. You see the delivery status of each message.\n"
            "5. You get one-tap calling to 112."
        )
        st.markdown("[**📞 Call 112**](tel:112)")
        if st.button("Cancel SOS demo"):
            st.session_state.sos_active = False
            st.session_state.history.insert(0, "SOS demo cancelled")
            st.rerun()

# ---------------------------------------------------------------
# SAFETY TIPS
# ---------------------------------------------------------------
st.markdown("### 📚 Quick safety tips")
tips = [
    ("🚗", "Travel", "Check the vehicle and driver details and share your trip with someone you trust."),
    ("🌙", "Night", "Prefer well-lit routes, keep your phone charged and tell someone your plan."),
    ("🚌", "Public transport", "Keep belongings close and know where the nearest exit is."),
    ("🔐", "Online", "Never share OTPs and be careful when sharing your live location."),
    ("🎒", "Personal", "Carry your essentials, trust your instincts and learn basic first aid."),
]
cols = st.columns(len(tips))
for col, (icon, title, text) in zip(cols, tips):
    with col:
        st.markdown(
            f'<div class="card"><h4>{icon} {title}</h4><p>{text}</p></div>',
            unsafe_allow_html=True,
        )

# ---------------------------------------------------------------
# EMERGENCY NUMBERS
# ---------------------------------------------------------------
st.markdown("### 📞 Emergency numbers (India)")
numbers = [
    ("181", "Women Helpline", "Support and guidance for women in distress"),
    ("1091", "Women Police Helpline", "Police help for women, where operational"),
    ("108", "Ambulance", "Emergency ambulance, depends on the state"),
    ("102", "National Ambulance Service", "Ambulance service, where available"),
    ("101", "Fire and Rescue", "Fire emergencies"),
    ("1930", "Cyber Financial Fraud", "Report online financial fraud"),
    ("1098", "Child Helpline", "Help for children in need"),
]
cards = (
    '<div class="num-card num-main"><div class="n">112</div>'
    '<div class="s">National Emergency Number</div>'
    '<div class="p">Police, fire and ambulance. Call this first in any emergency.</div>'
    '<a href="tel:112">Call 112</a></div>'
)
for n, name, purpose in numbers:
    cards += (
        f'<div class="num-card"><div class="n">{n}</div>'
        f'<div class="s">{name}</div><div class="p">{purpose}</div>'
        f'<a href="tel:{n}">Call {n}</a></div>'
    )
st.markdown(f'<div class="num-grid">{cards}</div>', unsafe_allow_html=True)
st.caption("Availability of some numbers varies by state. Calling links work on phones.")

# ---------------------------------------------------------------
# NEARBY HELP + RECENT ACTIVITY
# ---------------------------------------------------------------
st.markdown("### 📍 Nearby help and 🕘 recent activity")
n_col, a_col = st.columns(2, gap="large")

with n_col:
    with st.container(border=True):
        st.markdown("**Nearby police stations and hospitals**")
        st.markdown(
            '<p class="empty">Not available yet. This is built in Phase 7 using GPS and '
            "OpenStreetMap data.</p>",
            unsafe_allow_html=True,
        )

with a_col:
    with st.container(border=True):
        st.markdown("**Recent activity (this session)**")
        if st.session_state.history:
            for item in st.session_state.history[:5]:
                st.markdown(f"- {item}")
        else:
            st.markdown('<p class="empty">No activity yet.</p>', unsafe_allow_html=True)

st.divider()
st.caption("SafeHer AI is a college project and does not replace official emergency services.")
