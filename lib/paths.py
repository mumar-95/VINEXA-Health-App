"""Project path helpers."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

DOCTOR_WELCOME_IMAGE = ASSETS / "doctor-welcome.png"
VINEXA_LOGO_IMAGE = ASSETS / "vinexa-logo.png"
