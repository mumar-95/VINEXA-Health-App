"""VINEXA Health ATM — Streamlit entrypoint (Phase 1)."""

from __future__ import annotations

import streamlit as st

from lib.header import render_header
from lib.languages import DEFAULT_LANGUAGE_CODE

st.set_page_config(
    page_title="VINEXA Health ATM",
    page_icon=":material/local_hospital:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "selected_language" not in st.session_state:
    st.session_state.selected_language = DEFAULT_LANGUAGE_CODE

welcome_page = st.Page(
    "app_pages/welcome.py",
    title="Welcome",
    icon=":material/waving_hand:",
    default=True,
)

checkup_page = st.Page(
    "app_pages/checkup.py",
    title="Checkup",
    icon=":material/medical_services:",
    url_path="checkup",
)

page = st.navigation([welcome_page, checkup_page], position="hidden")
render_header()
page.run()
