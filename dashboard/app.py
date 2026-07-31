from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from components.cards import metric_card
from components.charts import bar_chart, histogram_chart, line_chart, pie_chart, scatter_chart
from components.sidebar import render_sidebar
from utils.load_data import (
    load_company_segments,
    load_investment_opportunities,
    load_master_dataset,
    load_profitability_rankings,
    load_risk_analysis,
    load_top_growth_companies,
)

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "outputs"


st.set_page_config(page_title="B100 Intelligence", page_icon="📊", layout="wide")


def render_theme() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(180deg, #09111d 0%, #0f172a 100%);
            color: #edf6ff;
        }
        .stSidebar {
            background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
            border-right: 1px solid rgba(148,163,184,0.18);
        }
        .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
        }
        div[data-testid="stMetric"] {
            background: rgba(15,23,42,0.8);
            border: 1px solid rgba(148,163,184,0.2);
            border-radius: 18px;
            box-shadow: 0 10px 30px rgba(15,23,42,0.25);
        }
        h1, h2, h3 {
            color: #f8fbff;
            letter-spacing: -0.02em;
        }
        .stDataFrame {
            border-radius: 14px;
            overflow: hidden;
        }
        .stTabs [role="tablist"] {
            gap: 0.5rem;
        }
        .stTabs [role="tab"] {
            height: 2.5rem;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: rgba(15, 23, 42, 0.75);
            color: #edf6ff;
            border-radius: 12px;
            overflow: hidden;
        }
        th, td {
            padding: 0.55rem 0.75rem;
            border-bottom: 1px solid rgba(148,163,184,0.18);
            text-align: left;
            vertical-align: top;
            font-size: 0.8rem;
        }
        th {
            background: rgba(30, 41, 59, 0.9);
            position: sticky;
            top: 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_html_table(df: pd.DataFrame, max_rows: int = 20) -> None:
    if df.empty:
        st.info("No data available.")
        return
    head = df.head(max_rows).copy()
    for col in head.columns:
        head[col] = head[col].map(lambda value: "" if pd.isna(value) else value)
    st.markdown(head.to_html(index=False, escape=False, justify="left", border=0), unsafe_allow_html=True)


def has_required_files() -> list[str]:
    required = [
        "master_dataset.csv",
        "company_segments.csv",
        "risk_analysis.csv",
        "investment_opportunities.csv",
        "profitability_rankings.csv",
        "top_growth_companies.csv",
    ]
    missing = [name for name in required if not (OUTPUT_DIR / name).exists()]
    return missing


def require_data() -> bool:
    missing = has_required_files()
    if missing:
        st.warning(f"Missing required dataset files: {', '.join(missing)}")
        return False
    return True


@st.cache_data
def compute_market_summary() -> dict:
    master = load_master_dataset()
    risk_df = load_risk_analysis()
    seg_df = load_company_segments()
    opp_df = load_investment_opportunities()

    if master.empty:
        return {
            "total_companies": 0,
            "avg_financial_health_score": 0,
            "avg_roe": 0,
            "avg_roa": 0,
            "avg_operating_margin": 0,
            "avg_net_margin": 0,
            "total_investment_opportunities": 0,
            "high_risk_companies": 0,
        }

    def mean_or_zero(column: str) -> float:
        return float(master[column].mean()) if column in master.columns and master[column].notna().any() else 0.0

    high_risk_count = 0
    if not risk_df.empty and "risk_category" in risk_df.columns:
        high_risk_count = int(
            risk_df.loc[
                ~risk_df["risk_category"].astype(str).str.contains("Low Risk", case=False, na=False),
                "company_name",
            ].nunique()
        )

    summary = {
        "total_companies": int(master["company_name"].nunique()),
        "avg_financial_health_score": mean_or_zero("financial_health_score"),
        "avg_roe": mean_or_zero("roe_calc"),
        "avg_roa": mean_or_zero("roa"),
        "avg_operating_margin": mean_or_zero("operating_profit_margin"),
        "avg_net_margin": mean_or_zero("net_profit_margin"),
        "total_investment_opportunities": int(len(opp_df)),
        "high_risk_companies": int(high_risk_count),
    }
    return summary


@st.cache_data
def company_selector_options() -> list[str]:
    master = load_master_dataset()
    if master.empty:
        return []
    return sorted(master["company_name"].dropna().unique().tolist())


@st.cache_data
def company_snapshot(company_name: str) -> pd.Series:
    master = load_master_dataset()
    if master.empty:
        return pd.Series(dtype=object)
    matches = master[master["company_name"] == company_name]
    if matches.empty:
        return pd.Series(dtype=object)
    return matches.iloc[0]


def render_company_snapshot(company_name: str) -> None:
    company = company_snapshot(company_name)
    if company.empty:
        return

    st.subheader(f"Company Analytics: {company_name}")
    metric_values = [
        ("Financial Health Score", company.get("financial_health_score", 0)),
        ("ROE", company.get("roe_calc", 0)),
        ("ROA", company.get("roa", 0)),
        ("Debt to Equity", company.get("debt_to_equity", 0)),
        ("Operating Margin", company.get("operating_profit_margin", 0)),
        ("Net Margin", company.get("net_profit_margin", 0)),
        ("Cash Conversion", company.get("cash_conversion", 0)),
        ("Interest Coverage", company.get("interest_coverage", 0)),
        ("Free Cash Flow", company.get("free_cash_flow", 0)),
    ]

    cols = st.columns(3)
    for i, (label, value) in enumerate(metric_values):
        with cols[i % 3]:
            metric_card(label, f"{value:.2f}" if isinstance(value, float) else str(value), None, "")

    history_df = load_master_dataset()
    history_df = history_df[history_df["company_name"] == company_name].copy()
    if not history_df.empty:
        if "year" in history_df.columns:
            history_df = history_df.sort_values("year")
        elif "year_x" in history_df.columns:
            history_df = history_df.sort_values("year_x")

        for title, field in [("Revenue", "sales"), ("Net Profit", "net_profit"), ("Operating Profit", "operating_profit"), ("Cash Flow", "net_cash_flow")]:
            if field in history_df.columns:
                chart_df = history_df[[field]].dropna().copy()
                if not chart_df.empty:
                    st.plotly_chart(line_chart(chart_df, field, f"{company_name} - {title}"), use_container_width=True)

    strength_items = []
    if pd.notna(company.get("roe_calc", 0)) and float(company.get("roe_calc", 0)) > 0:
        strength_items.append("Strong return profile")
    if pd.notna(company.get("operating_profit_margin", 0)) and float(company.get("operating_profit_margin", 0)) > 0:
        strength_items.append("Healthy operating efficiency")
    if pd.notna(company.get("free_cash_flow", 0)) and float(company.get("free_cash_flow", 0)) > 0:
        strength_items.append("Positive free cash flow")

    weakness_items = []
    if pd.notna(company.get("debt_to_equity", 0)) and float(company.get("debt_to_equity", 0)) > 1:
        weakness_items.append("Elevated leverage")
    if pd.notna(company.get("free_cash_flow", 0)) and float(company.get("free_cash_flow", 0)) < 0:
        weakness_items.append("Negative free cash flow")
    if pd.notna(company.get("net_profit_margin", 0)) and float(company.get("net_profit_margin", 0)) < 0:
        weakness_items.append("Weak profitability")

    left, right = st.columns(2)
    with left:
        st.markdown("### Strengths")
        st.write("; ".join(strength_items) if strength_items else "No major strength flagged")
    with right:
        st.markdown("### Weaknesses")
        st.write("; ".join(weakness_items) if weakness_items else "No major weakness flagged")


def market_overview() -> None:
    st.title("📈 Market Overview")
    st.caption("Portfolio health, market risk, and opportunity snapshot")

    if not require_data():
        return

    summary = compute_market_summary()
    master = load_master_dataset()
    seg_df = load_company_segments()
    risk_df = load_risk_analysis()
    opp_df = load_investment_opportunities()
    growth_df = load_top_growth_companies()
    profit_df = load_profitability_rankings()

    metrics = [
        ("Total Companies", f"{summary['total_companies']:,}", None, ""),
        ("Avg Financial Health Score", f"{summary['avg_financial_health_score']:.2f}", None, "Across all companies"),
        ("Avg ROE", f"{summary['avg_roe']:.2f}%", None, "Return on equity"),
        ("Avg ROA", f"{summary['avg_roa']:.2f}%", None, "Return on assets"),
        ("Avg Operating Margin", f"{summary['avg_operating_margin']:.2f}%", None, "Operating efficiency"),
        ("Avg Net Margin", f"{summary['avg_net_margin']:.2f}%", None, "Profitability"),
        ("Total Investment Opportunities", f"{summary['total_investment_opportunities']:,}", None, "From opportunity file"),
        ("Total High Risk Companies", f"{summary['high_risk_companies']:,}", None, "Non-low-risk names"),
    ]

    cols = st.columns(4)
    for i, (title, value, delta, help_text) in enumerate(metrics):
        with cols[i % 4]:
            metric_card(title, value, delta, help_text)

    seg_chart, risk_chart, health_chart = st.columns(3)

    if not seg_df.empty:
        seg_counts = seg_df["company_segment"].value_counts().reset_index()
        seg_counts.columns = ["segment", "count"]
        with seg_chart:
            st.plotly_chart(pie_chart(seg_counts, "segment", "count", "Company Segment Distribution"), use_container_width=True)

    if not risk_df.empty:
        risk_counts = risk_df["risk_category"].value_counts().reset_index()
        risk_counts.columns = ["risk_category", "count"]
        with risk_chart:
            st.plotly_chart(bar_chart(risk_counts, "risk_category", "count", "Risk Distribution"), use_container_width=True)

    if not master.empty and "financial_health_score" in master.columns:
        with health_chart:
            st.plotly_chart(histogram_chart(master["financial_health_score"].dropna(), "Financial Health Distribution"), use_container_width=True)

    growth_col, profit_col, opp_col = st.columns(3)

    if not growth_df.empty:
        top_growth = growth_df.sort_values("sales_cagr_pct", ascending=False).head(10)
        with growth_col:
            st.plotly_chart(bar_chart(top_growth, "company_name", "sales_cagr_pct", "Top Growth Companies", color_col="sales_cagr_pct", horizontal=True), use_container_width=True)

    if not profit_df.empty:
        top_profit = profit_df.sort_values("roe_calc", ascending=False).head(10)
        with profit_col:
            st.plotly_chart(bar_chart(top_profit, "company_name", "roe_calc", "Top Profitability Companies", color_col="roe_calc", horizontal=True), use_container_width=True)

    if not opp_df.empty:
        top_opp = opp_df.sort_values("investment_score", ascending=False).head(10)
        with opp_col:
            st.plotly_chart(bar_chart(top_opp, "company_name", "investment_score", "Top Investment Opportunities", color_col="investment_score", horizontal=True), use_container_width=True)


def company_explorer() -> None:
    st.title("🏢 Company Explorer")
    if not require_data():
        return

    master = load_master_dataset()
    if master.empty:
        st.info("Master dataset is empty.")
        return

    company_names = sorted(master["company_name"].dropna().unique().tolist())
    selected = st.selectbox("Select Company", company_names)
    company = master[master["company_name"] == selected].iloc[0]

    info_cols = st.columns(5)
    values = [
        ("Company Name", selected),
        ("Financial Health Score", f"{company.get('financial_health_score', 0):.2f}"),
        ("Category", company.get("company_segment", "N/A")),
        ("ROE", f"{company.get('roe_calc', 0):.2f}%"),
        ("ROA", f"{company.get('roa', 0):.2f}%"),
        ("Debt to Equity", f"{company.get('debt_to_equity', 0):.2f}"),
        ("Operating Margin", f"{company.get('operating_profit_margin', 0):.2f}%"),
        ("Net Margin", f"{company.get('net_profit_margin', 0):.2f}%"),
        ("Cash Conversion", f"{company.get('cash_conversion', 0):.2f}"),
        ("Interest Coverage", f"{company.get('interest_coverage', 0):.2f}"),
        ("Free Cash Flow", f"{company.get('free_cash_flow', 0):,.2f}"),
    ]

    for col, (label, value) in zip(info_cols, values[:5]):
        with col:
            metric_card(label, str(value), None, "")

    second_row = st.columns(6)
    for col, (label, value) in zip(second_row, values[5:]):
        with col:
            metric_card(label, str(value), None, "")

    history_df = master[master["company_name"] == selected].copy()
    if "year" in history_df.columns:
        history_df = history_df.sort_values("year")
    elif "year_x" in history_df.columns:
        history_df = history_df.sort_values("year_x")

    chart_fields = [
        ("Revenue", "sales"),
        ("Net Profit", "net_profit"),
        ("Operating Profit", "operating_profit"),
        ("Cash Flow", "net_cash_flow"),
    ]

    for title, field in chart_fields:
        if field not in history_df.columns:
            continue
        chart_df = history_df[[field]].dropna().copy()
        if chart_df.empty:
            continue
        st.plotly_chart(line_chart(chart_df, field, title), use_container_width=True)

    strengths = []
    if pd.notna(company.get("roe_calc", 0)) and float(company.get("roe_calc", 0)) > 0:
        strengths.append("Strong return profile")
    if pd.notna(company.get("operating_profit_margin", 0)) and float(company.get("operating_profit_margin", 0)) > 0:
        strengths.append("Positive operating margin")
    if pd.notna(company.get("free_cash_flow", 0)) and float(company.get("free_cash_flow", 0)) > 0:
        strengths.append("Healthy cash flow")

    weaknesses = []
    if pd.notna(company.get("debt_to_equity", 0)) and float(company.get("debt_to_equity", 0)) > 1:
        weaknesses.append("Elevated leverage")
    if pd.notna(company.get("free_cash_flow", 0)) and float(company.get("free_cash_flow", 0)) < 0:
        weaknesses.append("Negative free cash flow")
    if pd.notna(company.get("net_profit_margin", 0)) and float(company.get("net_profit_margin", 0)) < 0:
        weaknesses.append("Weak margin profile")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Strengths")
        st.write("; ".join(strengths) if strengths else "No major strength identified")
    with col2:
        st.subheader("Weaknesses")
        st.write("; ".join(weaknesses) if weaknesses else "No major weakness identified")

    pros = [
        "Competitive business model" if pd.notna(company.get("roe_calc", 0)) and float(company.get("roe_calc", 0)) > 0 else "Stable operating performance",
        "Cash generation potential" if pd.notna(company.get("free_cash_flow", 0)) and float(company.get("free_cash_flow", 0)) > 0 else "Conservative liquidity profile",
    ]
    cons = [
        "Debt sensitivity" if pd.notna(company.get("debt_to_equity", 0)) and float(company.get("debt_to_equity", 0)) > 1 else "Limited leverage headroom",
        "Cash flow pressure" if pd.notna(company.get("free_cash_flow", 0)) and float(company.get("free_cash_flow", 0)) < 0 else "No major concern flagged",
    ]

    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Pros")
        st.write("; ".join(pros))
    with col4:
        st.subheader("Cons")
        st.write("; ".join(cons))


def ranking() -> None:
    st.title("🏆 Ranking")
    if not require_data():
        return

    master = load_master_dataset()
    growth_df = load_top_growth_companies()
    profit_df = load_profitability_rankings()
    opp_df = load_investment_opportunities()

    rank_tables = {
        "Top 20 Financial Health": master.sort_values("financial_health_score", ascending=False).head(20) if "financial_health_score" in master.columns else pd.DataFrame(),
        "Top Growth": growth_df.sort_values("sales_cagr_pct", ascending=False).head(20) if not growth_df.empty else pd.DataFrame(),
        "Top Profitability": profit_df.sort_values("roe_calc", ascending=False).head(20) if not profit_df.empty else pd.DataFrame(),
        "Top Investment Opportunities": opp_df.sort_values("investment_score", ascending=False).head(20) if not opp_df.empty else pd.DataFrame(),
    }

    table_name = st.selectbox("Select Table", list(rank_tables.keys()))
    table_df = rank_tables[table_name]

    if table_df.empty:
        st.info("This ranking dataset is empty.")
        return

    if "company_segment" in master.columns:
        sector_options = ["All"] + sorted(master["company_segment"].dropna().unique().tolist())
        sector = st.selectbox("Sector", sector_options)
        if sector != "All" and "company_segment" in table_df.columns:
            table_df = table_df[table_df["company_segment"] == sector]

    if "financial_health_score" in table_df.columns:
        health = st.selectbox("Health Category", ["All", "High", "Medium", "Low"])
        if health != "All":
            q1 = table_df["financial_health_score"].quantile(0.25)
            q3 = table_df["financial_health_score"].quantile(0.75)
            if health == "High":
                table_df = table_df[table_df["financial_health_score"] >= q3]
            elif health == "Medium":
                table_df = table_df[(table_df["financial_health_score"] >= q1) & (table_df["financial_health_score"] <= q3)]
            else:
                table_df = table_df[table_df["financial_health_score"] <= q1]

    sort_mode = st.selectbox("Sort", ["Descending", "Ascending"])
    if sort_mode == "Descending":
        sort_value = table_df.select_dtypes(include="number").columns[0] if len(table_df.select_dtypes(include="number").columns) > 0 else table_df.columns[-1]
        table_df = table_df.sort_values(by=sort_value, ascending=False)
    else:
        sort_value = table_df.select_dtypes(include="number").columns[0] if len(table_df.select_dtypes(include="number").columns) > 0 else table_df.columns[-1]
        table_df = table_df.sort_values(by=sort_value, ascending=True)

    render_html_table(table_df, max_rows=20)
    csv = table_df.to_csv(index=False)
    st.download_button("Download CSV", csv, file_name=f"{table_name.lower().replace(' ', '_')}.csv", mime="text/csv")


def risk_analysis() -> None:
    st.title("⚠️ Risk Analysis")
    if not require_data():
        return

    risk_df = load_risk_analysis()
    if risk_df.empty:
        st.info("Risk analysis dataset is empty.")
        return

    risk_counts = risk_df["risk_category"].value_counts().reset_index()
    risk_counts.columns = ["risk_category", "count"]
    st.plotly_chart(bar_chart(risk_counts, "risk_category", "count", "Risk Distribution"), use_container_width=True)

    high_risk = risk_df[~risk_df["risk_category"].astype(str).str.contains("Low Risk", case=False, na=False)]
    if not high_risk.empty:
        st.subheader("High Risk Companies")
        render_html_table(high_risk, max_rows=20)

    st.subheader("Reasons")
    render_html_table(risk_counts, max_rows=20)

    debt_vs_coverage = scatter_chart(risk_df, "debt_to_equity", "interest_coverage", "Debt vs Interest Coverage", color_col="risk_category")
    cash_vs_debt = scatter_chart(risk_df, "free_cash_flow", "debt_to_equity", "Cash Flow vs Debt", color_col="risk_category", size_col="debt_to_equity")

    left, right = st.columns(2)
    with left:
        st.plotly_chart(debt_vs_coverage, use_container_width=True)
    with right:
        st.plotly_chart(cash_vs_debt, use_container_width=True)


def ai_financial_analyst() -> None:
    st.title("🤖 AI Financial Analyst")
    st.caption("UI preview only — backend integration not enabled yet")

    examples = [
        "Which companies show the strongest financial health?",
        "Which firms are most exposed to debt risk?",
        "List the best investment opportunities?",
    ]

    for example in examples:
        if st.button(example, key=f"prompt_{example[:10]}"):
            st.session_state["ai_last_prompt"] = example

    if "ai_last_prompt" in st.session_state:
        st.info(f"Selected prompt: {st.session_state['ai_last_prompt']}")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    prompt = st.chat_input("Ask B100 AI Financial Analyst")
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("assistant"):
            st.write("This AI interface is ready for backend integration. The model layer is not connected yet.")
        st.session_state.chat_history.append({"role": "assistant", "content": "This AI interface is ready for backend integration. The model layer is not connected yet."})

    if not st.session_state.chat_history:
        st.info("No conversation yet. Type a prompt or select an example.")


def main() -> None:
    render_theme()

    if "company_name" not in st.session_state:
        st.session_state.company_name = "All Companies"

    company_names = ["All Companies"] + company_selector_options()
    st.sidebar.markdown("---")
    selected_company = st.sidebar.selectbox("Select Company for Analytics", company_names, index=0)
    st.session_state.company_name = selected_company

    if selected_company != "All Companies":
        st.sidebar.success(f"Analytics mode: {selected_company}")
        render_company_snapshot(selected_company)
        st.markdown("<hr style='border:1px solid rgba(148,163,184,0.18); margin: 1.3rem 0;' />", unsafe_allow_html=True)

    selected = render_sidebar()
    page_map = {
        "📈 Market Overview": market_overview,
        "🏢 Company Explorer": company_explorer,
        "🏆 Ranking": ranking,
        "⚠️ Risk Analysis": risk_analysis,
        "🤖 AI Financial Analyst": ai_financial_analyst,
    }
    page_map[selected]()


if __name__ == "__main__":
    main()
