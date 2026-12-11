"""Shared by the FastAPI route and the single-app Streamlit deployment."""
from typing import Dict, Tuple

from backend.models.schemas import (
    AnalysisResponse, ComponentScores, JDComparison, SkillValidationDetails,
)
from backend.services.resume_analyzer import analyze_full_resume


def run_analysis(resume_text: str, job_description: str, nlp, embedder) -> Tuple[AnalysisResponse, Dict]:
    result = analyze_full_resume(
        resume_text=resume_text, nlp=nlp, embedder=embedder,
        job_description=job_description,
    )

    jd = None
    raw = result.get('jd_comparison')
    if raw:
        jd = JDComparison(
            match_percentage=round(float(raw.get('match_percentage', 0.0)), 1),
            semantic_similarity=round(float(raw.get('semantic_similarity', 0.0)), 3),
            matched_keywords=raw.get('matched_keywords', [])[:20],
            missing_keywords=raw.get('missing_keywords', [])[:15],
            skills_gap=raw.get('skills_gap', [])[:10],
        )
    result['keyword_match'] = jd.match_percentage if jd else 0.0

    response = AnalysisResponse(
        ATS_score=result['ats_score'],
        ats_score=result['ats_score'],
        component_scores=ComponentScores(**result['component_scores']),
        issues_summary=result['issues_summary'],
        detailed_feedback=result.get('detailed_feedback', []),
        jd_match_analysis=jd,
        jd_comparison=jd,
        skill_validation_details=SkillValidationDetails(**(result.get('skill_validation_details') or {})),
        keyword_match=result['keyword_match'],
        missing_keywords=result.get('missing_keywords', []),
        matched_keywords=result.get('matched_keywords', []),
        skills=list(result.get('skills', [])[:20]),
        strengths=result.get('strengths', []),
        interpretation=result.get('interpretation', ''),
    )
    return response, result
