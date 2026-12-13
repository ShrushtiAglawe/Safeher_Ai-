import streamlit as st

CSS = """
<style>
.hero {
    background: linear-gradient(135deg, #8E3FC4 0%, #C86DD7 55%, #F06292 100%);
    border-radius: 20px; padding: 22px 28px; color: white; margin-bottom: 18px;
}
.hero h1 { color: white; margin: 0 0 4px 0; font-size: 2rem; }
.hero p  { color: rgba(255,255,255,0.92); margin: 0; }
.card {
    border: 1px solid rgba(183,110,201,0.40);
    background: rgba(183,110,201,0.10);
    border-radius: 16px; padding: 16px 18px; height: 100%;
}
.card h4 { margin: 0 0 6px 0; font-size: 1rem; }
.card p  { margin: 0; font-size: 0.9rem; opacity: 0.85; }
.num-grid { display:grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 14px; }
.num-card {
    border: 1px solid rgba(183,110,201,0.40);
    background: rgba(183,110,201,0.10);
    border-radius: 16px; padding: 14px 16px;
}
.num-card .n { font-size: 1.7rem; font-weight: 800; }
.num-card .s { font-weight: 600; }
.num-card .p { font-size: 0.85rem; opacity: 0.8; margin-bottom: 8px; }
.num-card a {
    display:inline-block; text-decoration:none; font-weight:600;
    padding: 6px 14px; border-radius: 999px; background: #B76EC9; color: white !important;
}
.num-main { border: 2px solid #D32F2F; background: rgba(211,47,47,0.10); }
.num-main a { background: #D32F2F; }
.empty { opacity: 0.7; font-style: italic; }
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)


def page_header(title, subtitle):
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )