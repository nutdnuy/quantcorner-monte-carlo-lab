from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from qc_monte_carlo.models import SimulationResult
from qc_monte_carlo.portfolio import interval_profile


GRID_COLOR = "rgba(244,251,247,0.08)"
TEXT_COLOR = "rgba(244,251,247,0.72)"
PRIMARY = "#69f0ae"
SECONDARY = "#03dac6"

__all__ = [
    "GRID_COLOR",
    "TEXT_COLOR",
    "PRIMARY",
    "SECONDARY",
    "build_fan_chart",
    "build_terminal_distribution",
]


def _money_tick(value: float) -> str:
    sign = "-" if value < 0 else ""
    abs_value = abs(value)
    if abs_value >= 1_000_000:
        return f"{sign}${abs_value / 1_000_000:.1f}M"
    if abs_value >= 1_000:
        return f"{sign}${abs_value / 1_000:.0f}K"
    return f"{sign}${abs_value:,.0f}"


def _base_layout(title: str) -> dict[str, object]:
    return {
        "title": {
            "text": title,
            "font": {"color": "rgba(244,251,247,0.88)", "size": 18},
            "x": 0.02,
            "xanchor": "left",
        },
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(6,10,9,0.62)",
        "font": {"color": TEXT_COLOR, "family": "Inter, IBM Plex Sans, sans-serif"},
        "legend": {
            "orientation": "h",
            "yanchor": "top",
            "y": -0.2,
            "xanchor": "center",
            "x": 0.5,
            "font": {"color": TEXT_COLOR},
        },
        "margin": {"l": 56, "r": 24, "t": 72, "b": 120},
        "hovermode": "x unified",
    }


def _money_axis(max_value: float) -> dict[str, object]:
    steps = 4
    top = max(1.0, max_value)
    tickvals = [top * index / steps for index in range(steps + 1)]
    return {
        "gridcolor": GRID_COLOR,
        "zerolinecolor": GRID_COLOR,
        "tickfont": {"color": TEXT_COLOR},
        "title": {"text": "Portfolio value", "font": {"color": TEXT_COLOR}},
        "tickvals": tickvals,
        "ticktext": [_money_tick(value) for value in tickvals],
        "range": [0, top],
        "rangemode": "tozero",
    }


def build_fan_chart(result: SimulationResult) -> go.Figure:
    profile = interval_profile(result.config.intervals)
    frame = pd.DataFrame(result.band_rows())
    years = frame["year"]

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=years,
            y=frame[profile["outer_high"]],
            mode="lines",
            line={"width": 0},
            hoverinfo="skip",
            showlegend=False,
            name=None,
        )
    )
    fig.add_trace(
        go.Scatter(
            x=years,
            y=frame[profile["outer_low"]],
            customdata=frame[[profile["outer_low"], profile["outer_high"]]],
            mode="lines",
            fill="tonexty",
            fillcolor="rgba(105,240,174,0.12)",
            line={"width": 0},
            name=profile["outer_label"],
            hovertemplate=(
                "Year %{x:.0f}<br>"
                f"{profile['outer_label']} $%{{customdata[0]:,.0f}} - "
                "$%{customdata[1]:,.0f}<extra></extra>"
            ),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=years,
            y=frame[profile["inner_high"]],
            mode="lines",
            line={"width": 0},
            hoverinfo="skip",
            showlegend=False,
            name=None,
        )
    )
    fig.add_trace(
        go.Scatter(
            x=years,
            y=frame[profile["inner_low"]],
            customdata=frame[[profile["inner_low"], profile["inner_high"]]],
            mode="lines",
            fill="tonexty",
            fillcolor="rgba(3,218,198,0.18)",
            line={"width": 0},
            name=profile["inner_label"],
            hovertemplate=(
                "Year %{x:.0f}<br>"
                f"{profile['inner_label']} $%{{customdata[0]:,.0f}} - "
                "$%{customdata[1]:,.0f}<extra></extra>"
            ),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=years,
            y=frame["p50"],
            mode="lines",
            line={"color": PRIMARY, "width": 3},
            name="Median",
            hovertemplate="Year %{x:.0f}<br>Median $%{y:,.0f}<extra></extra>",
        )
    )

    y_top = max(result.max_y, float(frame[profile["outer_high"]].max())) * 1.05
    fig.update_layout(
        **_base_layout("Monte Carlo projection fan chart"),
        xaxis={
            "title": {"text": "Year", "font": {"color": TEXT_COLOR}},
            "gridcolor": GRID_COLOR,
            "zerolinecolor": GRID_COLOR,
            "tickfont": {"color": TEXT_COLOR},
        },
        yaxis=_money_axis(y_top),
    )
    return fig


def build_terminal_distribution(result: SimulationResult) -> go.Figure:
    fig = go.Figure(
        data=[
            go.Histogram(
                x=list(result.terminal),
                nbinsx=24,
                name="Ending value",
                marker={
                    "color": "rgba(105,240,174,0.62)",
                    "line": {"color": PRIMARY, "width": 1},
                },
                opacity=0.88,
                hovertemplate="Ending value $%{x:,.0f}<br>Paths %{y}<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        **_base_layout("Ending value distribution"),
        bargap=0.04,
        xaxis={
            "title": {"text": "Ending value", "font": {"color": TEXT_COLOR}},
            "gridcolor": GRID_COLOR,
            "zerolinecolor": GRID_COLOR,
            "tickfont": {"color": TEXT_COLOR},
        },
        yaxis={
            "title": {"text": "Paths", "font": {"color": TEXT_COLOR}},
            "gridcolor": GRID_COLOR,
            "zerolinecolor": GRID_COLOR,
            "tickfont": {"color": TEXT_COLOR},
        },
    )
    return fig
