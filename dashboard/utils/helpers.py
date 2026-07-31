from __future__ import annotations

from typing import Any


def safe_float(value: Any, default: float = 0.0) -> float:
    try:
        if value is None or value == "":
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def format_pct(value: Any, digits: int = 2) -> str:
    return f"{safe_float(value):.{digits}f}%"


def format_currency(value: Any, digits: int = 2) -> str:
    return f"{safe_float(value):,.{digits}f}"


def headline_label(value: Any, default: str = "N/A") -> str:
    return str(value) if value is not None and str(value).strip() != "" else default
