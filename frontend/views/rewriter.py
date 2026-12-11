import streamlit as st

from backend.services.bullet_rewriter import rewrite_bullet


def render() -> None:
    st.title("✍️ AI Bullet Rewriter")
    if not st.session_state.get("access_token"):
        st.warning("⚠️ Sign in from the sidebar to use this.")
        return
    bullet = st.text_area("Paste one resume bullet point", max_chars=500)
    role = st.text_input("Target role (optional)", max_chars=80)
    if st.button("Rewrite", type="primary"):
        try:
            with st.spinner("Rewriting..."):
                for option in rewrite_bullet(bullet, role):
                    st.code(option, language=None, wrap_lines=True)
        except Exception as exc:
            st.error(str(exc))
