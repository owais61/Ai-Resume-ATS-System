# AI Resume ATS Scorer

Scores a resume against a job description and suggests improvements.

**Credit:** based on a certification course project by the instructor:
https://github.com/shradha-khapra/ai-resume-ats

## Changes in this version
- Moved to a supported Groq model and fixed the JSON retry bug
- Single-app Streamlit deployment (FastAPI backend still works)
- New AI bullet rewriter
- Fixed a syntax error that stopped analysis from running
- Per-visitor auth client, HTML escaping in reports, secrets ignored by git
- Location check wired in; removed marks for a grammar check that did not exist
- Added tests

## Run locally
    pip install -r requirements.txt pytest
    cp secrets.toml.example .streamlit/secrets.toml   # create the folder, fill keys
    streamlit run frontend/streamlit_app.py
    python -m pytest
