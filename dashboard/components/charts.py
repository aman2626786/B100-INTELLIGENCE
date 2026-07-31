from __future__ import annotations

import pandas as pd
import plotly.express as px


def pie_chart(df: pd.DataFrame, names_col: str, values_col: str, title: str):
    fig = px.pie(
        df,
        names=names_col,
        values=values_col,
        hole=0.5,
        color_discrete_sequence=px.colors.qualitative.Plotly,
        template="plotly_dark",
    )
    fig.update_traces(
        textinfo="label+percent",
        textposition="inside",
        insidetextorientation="radial",
        marker_line=dict(width=1, color="#0b1220"),
        hovertemplate="<b>%{label}</b><br>Count: %{value}<extra></extra>",
    )
    fig.update_layout(
        title=title,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=30, b=10, l=10, r=10),
        legend=dict(
            title="Category",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            font=dict(size=11),
        ),
        font=dict(size=12, color="#e5eefb"),
        height=420,
    )
    return fig


def bar_chart(df: pd.DataFrame, x_col: str, y_col: str, title: str, color_col: str | None = None, horizontal: bool = False):
    if horizontal:
        fig = px.bar(
            df,
            x=x_col,
            y=y_col,
            color=color_col if color_col else y_col,
            orientation="h",
            color_continuous_scale="Blues",
            template="plotly_dark",
        )
        fig.update_traces(texttemplate='%{x}', textposition='outside', cliponaxis=False)
        fig.update_layout(
            title=title,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=30, b=10, l=10, r=10),
            legend=None,
            xaxis_title=x_col,
            yaxis_title="",
            font=dict(size=11, color="#e5eefb"),
            height=420,
        )
        fig.update_yaxes(automargin=True)
        fig.update_xaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    else:
        fig = px.bar(
            df,
            x=x_col,
            y=y_col,
            color=color_col if color_col else x_col,
            color_discrete_sequence=px.colors.qualitative.Set2,
            template="plotly_dark",
        )
        fig.update_traces(texttemplate='%{y}', textposition='outside', cliponaxis=False)
        fig.update_layout(
            title=title,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=30, b=40, l=20, r=20),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="left",
                x=0,
                font=dict(size=11),
            ),
            xaxis_tickangle=-35,
            font=dict(size=11, color="#e5eefb"),
            height=420,
        )
        fig.update_xaxes(showgrid=False)
        fig.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    return fig


def histogram_chart(series: pd.Series, title: str):
    fig = px.histogram(series, nbins=20, color_discrete_sequence=["#3b82f6"], template="plotly_dark")
    fig.update_layout(
        title=title,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=30, b=10, l=20, r=20),
        height=420,
        font=dict(size=11, color="#e5eefb"),
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    fig.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    return fig


def line_chart(df: pd.DataFrame, y_col: str, title: str):
    fig = px.line(df, y=y_col, markers=True, template="plotly_dark")
    fig.update_traces(line=dict(width=3), marker=dict(size=7), hovertemplate="%{y}<extra></extra>")
    fig.update_layout(
        title=title,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=30, b=10, l=20, r=10),
        height=260,
        font=dict(size=11, color="#e5eefb"),
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    return fig


def scatter_chart(df: pd.DataFrame, x_col: str, y_col: str, title: str, color_col: str = None, size_col: str = None):
    clean_df = df.copy()
    for column in [x_col, y_col]:
        if column in clean_df.columns:
            clean_df[column] = pd.to_numeric(clean_df[column], errors="coerce")

    if size_col and size_col in clean_df.columns:
        clean_df[size_col] = pd.to_numeric(clean_df[size_col], errors="coerce")
        clean_df = clean_df.dropna(subset=[x_col, y_col, size_col]).copy()
    else:
        clean_df = clean_df.dropna(subset=[x_col, y_col]).copy()

    size_arg = size_col if size_col and size_col in clean_df.columns else None

    fig = px.scatter(
        clean_df,
        x=x_col,
        y=y_col,
        color=color_col if color_col and color_col in clean_df.columns else None,
        size=size_arg,
        hover_name="company_name",
        template="plotly_dark",
    )
    fig.update_traces(marker=dict(line=dict(width=0.5, color="#0b1220")))
    fig.update_layout(
        title=title,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=30, b=10, l=20, r=10),
        height=420,
        font=dict(size=11, color="#e5eefb"),
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    fig.update_yaxes(showgrid=True, gridcolor="rgba(148,163,184,0.15)")
    return fig
