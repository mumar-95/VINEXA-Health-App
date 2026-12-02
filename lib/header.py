"""Shared VINEXA kiosk header."""

from __future__ import annotations

import streamlit as st

from lib.i18n import get_copy
from lib.paths import VINEXA_LOGO_IMAGE


def render_header() -> None:
    copy = get_copy(st.session_state.get("selected_language", "en"))
    brand_col, site_col = st.columns([2.2, 1], vertical_alignment="center")

    with brand_col:
        st.image(
            str(VINEXA_LOGO_IMAGE),
            alt="VINEXA — AI Healthcare Intelligence | Any Time Clinic • Health ATM",
            width=360,
        )

    with site_col:
        st.markdown(f"**{copy['site_label']}**")
        st.caption(copy["kiosk_label"])
