"""Placeholder checkup destination for Phase 1."""

from __future__ import annotations

import streamlit as st

from lib.i18n import get_copy
from lib.languages import get_language_by_code
from lib.styles import inject_welcome_styles

selected_code = st.session_state.get("selected_language", "en")
copy = get_copy(selected_code)
language = get_language_by_code(selected_code)
inject_welcome_styles(selected_code)

with st.container(border=True):
    st.header(copy["checkup_title"])
    st.write(copy["checkup_message"])
    st.caption(f"{copy['selected_language_label']}: {language['display']}")
    if st.button(
        copy["back"],
        icon=":material/arrow_back:",
        width="stretch",
        key="back_to_welcome",
    ):
        st.switch_page("app_pages/welcome.py")
