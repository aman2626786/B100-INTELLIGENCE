from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = BASE_DIR / "outputs"


@st.cache_data
def read_output_csv(file_name: str) -> pd.DataFrame:
    file_path = OUTPUT_DIR / file_name
    if not file_path.exists():
        raise FileNotFoundError(f"Missing required dataset: {file_name}")
    return pd.read_csv(file_path)


@st.cache_data
def load_master_dataset() -> pd.DataFrame:
    df = read_output_csv("master_dataset.csv")
    if df.empty:
        return df
    df = df.drop_duplicates(subset=["company_name"]).copy()
    for column in ["financial_health_score", "investment_score", "roe_calc", "roa", "operating_profit_margin", "net_profit_margin"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


@st.cache_data
def load_company_segments() -> pd.DataFrame:
    return read_output_csv("company_segments.csv")


@st.cache_data
def load_risk_analysis() -> pd.DataFrame:
    df = read_output_csv("risk_analysis.csv")
    if df.empty:
        return df
    for column in ["debt_to_equity", "interest_coverage", "free_cash_flow"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


@st.cache_data
def load_investment_opportunities() -> pd.DataFrame:
    df = read_output_csv("investment_opportunities.csv")
    if df.empty:
        return df
    for column in ["investment_score", "sales_cagr_pct", "profit_cagr_pct", "roe_calc"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


@st.cache_data
def load_profitability_rankings() -> pd.DataFrame:
    df = read_output_csv("profitability_rankings.csv")
    if df.empty:
        return df
    for column in ["roe_calc", "operating_profit_margin", "net_profit_margin"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")
    return df


@st.cache_data
def load_top_growth_companies() -> pd.DataFrame:
    df = read_output_csv("top_growth_companies.csv")
    if df.empty:
        return df
    if "sales_cagr_pct" in df.columns:
        df["sales_cagr_pct"] = pd.to_numeric(df["sales_cagr_pct"], errors="coerce")
    return df


@st.cache_data
def load_company_insights() -> pd.DataFrame:
    return read_output_csv("company_insights.csv")


@st.cache_data
def load_executive_summary() -> pd.DataFrame:
    return read_output_csv("executive_summary.csv")


@st.cache_data
def load_risk_companies() -> pd.DataFrame:
    return read_output_csv("risk_companies.csv")


@st.cache_data
def all_dataset_names() -> list[str]:
    return [
        "master_dataset.csv",
        "company_segments.csv",
        "risk_analysis.csv",
        "investment_opportunities.csv",
        "profitability_rankings.csv",
        "top_growth_companies.csv",
        "company_insights.csv",
        "executive_summary.csv",
    ]
