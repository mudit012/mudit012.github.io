from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Mudit Tripathi | Portfolio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

portfolio_file = Path(__file__).parent / "index.html"

portfolio_html = portfolio_file.read_text(encoding="utf-8")

components.html(
    portfolio_html,
    height=3200,
    scrolling=True
)
