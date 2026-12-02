"""Welcome and language-selection screen."""

from __future__ import annotations

import streamlit as st

from lib.i18n import get_copy
from lib.languages import DEFAULT_LANGUAGE_CODE, LANGUAGES
from lib.paths import DOCTOR_WELCOME_IMAGE
from lib.styles import inject_welcome_styles

if "selected_language" not in st.session_state:
    st.session_state.selected_language = DEFAULT_LANGUAGE_CODE

selected_code = st.session_state.selected_language
copy = get_copy(selected_code)
inject_welcome_styles(selected_code)

with st.container(border=True):
    doctor_col, card_col = st.columns([1.05, 1], gap="medium")

    with doctor_col:
        st.image(
            str(DOCTOR_WELCOME_IMAGE),
            alt=copy["doctor_alt"],
            width="stretch",
        )

    with card_col:
        st.caption(copy["get_started"])
        st.header(copy["welcome_title"])
        st.markdown(f"**{copy['welcome_subtitle']}**")
        st.caption(copy["welcome_description"])
        st.divider()
        st.markdown(f"**{copy['select_language']}**")

        row1 = st.columns(3, gap="small")
        row2 = st.columns(3, gap="small")
        language_slots = [*row1, row2[0], row2[1]]

        for language, slot in zip(LANGUAGES, language_slots, strict=True):
            is_selected = language["code"] == selected_code
            label = (
                f"{language['flag']} {language['display']}  ✓"
                if is_selected
                else f"{language['flag']} {language['display']}"
            )
            with slot:
                if st.button(
                    label,
                    key=f"lang_{language['code']}",
                    width="stretch",
                    type="secondary",
                ):
                    st.session_state.selected_language = language["code"]
                    st.rerun()

        st.write("")
        if st.button(
            copy["start_checkup"],
            type="primary",
            icon=":material/arrow_forward:",
            width="stretch",
            key="start_checkup",
        ):
            st.switch_page("app_pages/checkup.py")

        st.caption(copy["helper"])

    st.divider()

    privacy_col, note_col, emergency_col = st.columns(3, gap="medium")
    with privacy_col:
        st.markdown(f"**{copy['privacy_title']}**")
        st.caption(copy["privacy_body"])
    with note_col:
        st.markdown(f"**{copy['note_title']}**")
        st.caption(copy["note_body"])
    with emergency_col:
        st.caption(copy["emergency"])
