from qc_monte_carlo.charts import build_fan_chart, build_terminal_distribution
from qc_monte_carlo.models import SimulationConfig
from qc_monte_carlo.simulation import run_simulation


ROWS = [
    {"asset_id": "us_stock", "weight_pct": 60.0},
    {"asset_id": "treasury_notes", "weight_pct": 40.0},
]


def test_build_fan_chart_uses_interval_labels():
    result = run_simulation(SimulationConfig(paths=120, seed=7, intervals="wide"), ROWS)
    fig = build_fan_chart(result)
    trace_names = [trace.name for trace in fig.data]
    assert "P5-P95" in trace_names
    assert "P20-P80" in trace_names
    assert "Median" in trace_names
    assert fig.layout.paper_bgcolor == "rgba(0,0,0,0)"
    assert fig.layout.plot_bgcolor == "rgba(6,10,9,0.62)"


def test_chart_legend_is_centered_below_plot_with_wrapping_space():
    result = run_simulation(SimulationConfig(paths=120, seed=7), ROWS)
    fig = build_fan_chart(result)

    assert fig.layout.legend.orientation == "h"
    assert fig.layout.legend.xanchor == "center"
    assert fig.layout.legend.x == 0.5
    assert fig.layout.legend.yanchor == "top"
    assert fig.layout.legend.y < 0
    assert fig.layout.margin.t >= 72
    assert fig.layout.margin.b >= 112


def test_build_terminal_distribution_has_histogram_trace():
    result = run_simulation(SimulationConfig(paths=120, seed=8), ROWS)
    fig = build_terminal_distribution(result)
    assert len(fig.data) == 1
    assert fig.data[0].type == "histogram"
    assert fig.data[0].name == "Ending value"
