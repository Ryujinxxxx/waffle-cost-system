from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Booth Cost System", page_icon="🧇", layout="wide")

# Hide Streamlit's default padding/header so the tool fills the page
st.markdown(
    "<style>.block-container{padding:0.5rem 0.5rem 0 0.5rem;max-width:100%}"
    "header{visibility:hidden}</style>",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "booth_cost_system.html").read_text(encoding="utf-8")
components.html(html, height=2600, scrolling=True)
