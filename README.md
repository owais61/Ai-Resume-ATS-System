# AI Resume ATS Scorer

Scores a resume against a job description and suggests improvements.

## Features
- ATS score with a five-part breakdown
- Job description matching using semantic similarity
- AI bullet point rewriter
- Analysis history and PDF reports

## Tech Stack
Python, Streamlit, FastAPI, spaCy, Sentence Transformers, Groq, Supabase

## Run Locally
    pip install -r requirements.txt pytest
    streamlit run frontend/streamlit_app.py

Add your keys in `.streamlit/secrets.toml` (see `secrets.toml.example`) and run `supabase_setup.sql` in your Supabase project.

## Tests
    python -m pytest

## About
Developed as part of an AI certification course, with AI-assisted enhancements.
Base code: [course repository](https://github.com/shradha-khapra/ai-resume-ats).
