"""Single-app mode: run the backend code inside Streamlit."""
import asyncio
from functools import wraps

import requests
import streamlit as st

from backend.core.config import SENTENCE_TRANSFORMER_MODEL, SPACY_MODEL_PRIMARY
from backend.database import supabase_db


def _as_request_error(func):
    # The views already handle requests.RequestException.
    @wraps(func)
    def wrapper(*args):
        try:
            return func(*args)
        except Exception as exc:
            raise requests.RequestException(str(exc)) from exc
    return wrapper


@st.cache_resource(show_spinner="Loading AI models (first run only)...")
def _models():
    import spacy
    from sentence_transformers import SentenceTransformer
    return spacy.load(SPACY_MODEL_PRIMARY), SentenceTransformer(SENTENCE_TRANSFORMER_MODEL)


def _user_id() -> str:
    # Set only after Supabase sign-in, held server-side in this session.
    user_id = st.session_state.get("user_id")
    if not user_id:
        raise PermissionError("Please sign in again.")
    return user_id


@_as_request_error
def analyze_resume(resume_file, job_description):
    from backend.services.pipeline import run_analysis
    from backend.services.resume_parser import parse_resume_file

    user_id = _user_id()
    text, _ = parse_resume_file(resume_file.getvalue(), resume_file.name)
    response, result = run_analysis(text, job_description, *_models())
    asyncio.run(supabase_db.save_analysis(user_id, resume_file.name, result))
    return response.model_dump()


@_as_request_error
def get_history():
    return asyncio.run(supabase_db.get_user_history(_user_id()))


@_as_request_error
def delete_history_entry(analysis_id):
    if not asyncio.run(supabase_db.delete_analysis(analysis_id, _user_id())):
        raise RuntimeError("Could not delete this entry.")


@_as_request_error
def generate_pdf(analysis_data):
    from backend.services.pdf_export import generate_combined_pdf
    from backend.services.report_generator import generate_html_reports
    return generate_combined_pdf(generate_html_reports(analysis_data))


@_as_request_error
def get_history_pdf(analysis_id):
    for item in get_history():
        if item["id"] == analysis_id:
            return generate_pdf(item["analysis_result"])
    raise RuntimeError("Analysis not found")
