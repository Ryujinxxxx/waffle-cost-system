from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Booth Cost System", page_icon="🧇", layout="wide")

st.markdown(
    "<style>.block-container{padding:0.5rem 0.5rem 0 0.5rem;max-width:100%}"
    "header{visibility:hidden}</style>",
    unsafe_allow_html=True,
)

here = Path(__file__).parent
# Use the expected name, otherwise fall back to any .html file in the same folder
target = here / "booth_cost_system.html"
if not target.exists():
    found = sorted(here.glob("*.html"))
    target = found[0] if found else None

if target is None:
    st.error("No .html file found next to app.py. Upload booth_cost_system.html to the SAME folder as app.py in your GitHub repo.")
    st.write("Files Streamlit can see here:", sorted(p.name for p in here.iterdir()))
else:
    components.html(target.read_text(encoding="utf-8"), height=2600, scrolling=True)
