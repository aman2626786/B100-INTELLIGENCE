from __future__ import annotations

import streamlit as st


def render_sidebar() -> str:
    st.sidebar.title("📊 B100 Intelligence")
    st.sidebar.caption("AI-Powered Financial Intelligence Platform")

    pages = {
        "📈 Market Overview": "overview",
        "🏢 Company Explorer": "explorer",
        "🏆 Ranking": "ranking",
        "⚠️ Risk Analysis": "risk",
        "🤖 AI Financial Analyst": "ai",
    }

    return st.sidebar.radio("Navigation", list(pages.keys()), index=0)
