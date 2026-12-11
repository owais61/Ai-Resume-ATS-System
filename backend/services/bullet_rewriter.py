from backend.services.groq_parser import _call_groq, _get_client, _try_parse_json

SYSTEM_PROMPT = (
    "You improve resume bullet points. Never invent numbers, tools, or achievements "
    "that are not in the input. Where a metric would help, write [add number]. "
    'Return ONLY JSON: {"options": ["...", "...", "..."]}'
)


def rewrite_bullet(bullet: str, target_role: str = "") -> list[str]:
    bullet = bullet.strip()
    if not bullet:
        raise ValueError("Enter a bullet point first.")
    prompt = f"Target role: {target_role.strip() or 'not given'}\nBullet: {bullet[:500]}"
    data = _try_parse_json(_call_groq(_get_client(), SYSTEM_PROMPT, prompt))
    options = data.get("options") if isinstance(data, dict) else None
    if not options:
        raise ValueError("The model returned no suggestions. Try again.")
    return [str(o) for o in options[:3]]
