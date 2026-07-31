from __future__ import annotations

import streamlit as st


def metric_card(title: str, value: str, delta: str | None = None, help_text: str = "") -> None:
    delta_html = f'<div style="margin-top: 0.35rem; color: #9fb3cc; font-size: 0.75rem;">{delta}</div>' if delta else ""
    help_html = f'<div style="margin-top: 0.2rem; color: #9fb3cc; font-size: 0.72rem;">{help_text}</div>' if help_text else ""

    st.markdown(
        f"""
        <div style="
            background: rgba(15, 23, 42, 0.9);
            border: 1px solid rgba(148, 163, 184, 0.2);
            border-radius: 18px;
            padding: 1rem 1rem 0.75rem;
            box-shadow: 0 10px 30px rgba(15,23,42,0.25);
            height: 100%;
        ">
            <div style="font-size: 0.72rem; color: #9fb3cc; letter-spacing: 0.08em; text-transform: uppercase; margin-bottom: 0.35rem;">{title}</div>
            <div style="font-size: 1.75rem; font-weight: 700; color: #f8fbff; line-height: 1.2;">{value}</div>
            {delta_html}
            {help_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def highlight_box(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(135deg, rgba(59,130,246,0.12), rgba(34,197,94,0.08));
            border: 1px solid rgba(59,130,246,0.18);
            border-radius: 16px;
            padding: 0.9rem 1rem;
            margin-bottom: 1rem;
        ">
            <div style="font-size: 0.72rem; letter-spacing: 0.08em; text-transform: uppercase; color: #9fb3cc; margin-bottom: 0.35rem;">{title}</div>
            <div style="color: #edf6ff; font-size: 1rem; line-height: 1.5;">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
