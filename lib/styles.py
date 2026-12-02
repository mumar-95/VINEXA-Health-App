"""Welcome-screen style helpers matching the VINEXA language card reference."""

from __future__ import annotations

import streamlit as st

from lib.languages import LANGUAGES


def inject_welcome_styles(selected_code: str) -> None:
    """Apply exact pill/language-card styling via keyed widget CSS."""
    selected_rules = "\n".join(
        (
            f""".st-key-lang_{language["code"]} button {{
  border: 2px solid #00B5D8 !important;
  background: #FFFFFF !important;
  box-shadow: 0 0 0 3px rgba(0, 181, 216, 0.22) !important;
}}"""
            if language["code"] == selected_code
            else f""".st-key-lang_{language["code"]} button {{
  border: 1.5px solid #D0D7DE !important;
  background: #FFFFFF !important;
  box-shadow: none !important;
}}"""
        )
        for language in LANGUAGES
    )

    st.html(
        f"""
<style>
  .st-key-start_checkup button,
  .st-key-back_to_welcome button {{
    border-radius: 999px !important;
    min-height: 3.1rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.04em !important;
  }}

  .st-key-lang_en button,
  .st-key-lang_te button,
  .st-key-lang_hi button,
  .st-key-lang_ta button,
  .st-key-lang_kn button {{
    border-radius: 999px !important;
    min-height: 3rem !important;
    justify-content: flex-start !important;
    text-align: left !important;
    font-weight: 600 !important;
    color: #0F2B4C !important;
    padding-left: 0.95rem !important;
    padding-right: 0.95rem !important;
  }}

  {selected_rules}
</style>
"""
    )
