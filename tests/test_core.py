from backend.services import groq_parser
from backend.services.ats_scorer import _calc_content_score
from backend.utils.matching import fuzzy_match_keywords


def test_alias_matching():
    result = fuzzy_match_keywords(["ReactJS", "sklearn"], ["react", "scikit-learn", "docker"])
    assert result["missing"] == ["docker"]


def test_empty_content_scores_zero():
    assert _calc_content_score("", [], {}) == 0


def test_valid_json_needs_one_llm_call(monkeypatch):
    calls = []
    monkeypatch.setattr(groq_parser, "_get_client", lambda: None)
    monkeypatch.setattr(groq_parser, "_call_groq", lambda *a: calls.append(a) or '{"name": "A"}')
    assert groq_parser.parse_resume("text")["name"] == "A"
    assert len(calls) == 1
