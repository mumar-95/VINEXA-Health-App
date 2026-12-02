# VINEXA Health ATM

Kiosk-friendly healthcare welcome application for Any Time Clinic.

**Phase 1:** welcome screen, preferred-language selection, and a checkup placeholder. Groq is prepared as a secure server-side proxy for later phases.

## Primary frontend (Streamlit)

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Open the URL Streamlit prints (usually http://localhost:8501).

| Route | Purpose |
|-------|---------|
| Welcome (default) | Branding, language selection, Start Checkup |
| `/checkup` | Placeholder next step (selected language preserved) |

## Optional React frontend

The earlier Vite + React UI remains under `frontend/` if you want that stack:

```bash
npm install
npm run dev:frontend
```

## Groq API foundation (backend)

```bash
cp backend/.env.example backend/.env
# add GROQ_API_KEY locally — never commit it
npm install
npm run dev:backend
```

The welcome screen does **not** call Groq. Future checkup screens should call `POST /api/groq/chat` on the Express backend only.
