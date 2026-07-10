from __future__ import annotations

import html
import sys
from collections.abc import Mapping, MutableMapping, Sequence
from dataclasses import fields
from pathlib import Path
from typing import Any, Optional

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent
SRC_PATH = PROJECT_ROOT / "src"
if SRC_PATH.exists():
    src_path_text = str(SRC_PATH)
    if src_path_text not in sys.path:
        sys.path.insert(0, src_path_text)

from qc_monte_carlo import charts, models, portfolio, simulation, styles


EDITOR_ASSET_COLUMN = "Asset Class"
EDITOR_WEIGHT_COLUMN = "Weight %"
GUIDED_COLUMN_WIDTHS = (0.25, 0.30, 0.45)


def fmt_money(value: float) -> str:
    sign = "-" if value < 0 else ""
    absolute = abs(value)
    if absolute >= 1_000_000:
        return f"{sign}${absolute / 1_000_000:.2f}M"
    if absolute >= 1_000:
        return f"{sign}${absolute / 1_000:.1f}K"
    return f"{sign}${absolute:,.0f}"


def fmt_pct(value: float) -> str:
    return f"{value * 100:.1f}%"


def label_from_value(mapping: Mapping[str, Any], value: Any) -> str:
    for label, mapped_value in mapping.items():
        if mapped_value == value:
            return label
    raise ValueError(f"Unknown option value: {value!r}")


def rows_to_editor_data(rows: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    data: list[dict[str, Any]] = []
    for row in rows:
        asset_id = str(row.get("asset_id", "") or "")
        if asset_id:
            try:
                asset_name = models.asset_by_id(asset_id).name
            except KeyError:
                asset_name = asset_id
        else:
            asset_name = ""
        data.append(
            {
                EDITOR_ASSET_COLUMN: asset_name,
                EDITOR_WEIGHT_COLUMN: float(row.get("weight_pct", 0.0) or 0.0),
            }
        )
    return data


def editor_data_to_rows(data: Any) -> list[dict[str, Any]]:
    if isinstance(data, pd.DataFrame):
        records = data.to_dict("records")
    else:
        records = list(data)

    asset_options = models.asset_options()
    asset_ids = {asset.id for asset in models.ASSET_UNIVERSE}
    rows: list[dict[str, Any]] = []

    for record in records:
        asset_label = record.get(EDITOR_ASSET_COLUMN, "")
        if asset_label is None or pd.isna(asset_label):
            asset_label = ""
        asset_label = str(asset_label)

        weight = record.get(EDITOR_WEIGHT_COLUMN, 0.0)
        if weight is None or pd.isna(weight):
            weight = 0.0

        if asset_label in asset_options:
            asset_id = asset_options[asset_label]
        elif asset_label in asset_ids:
            asset_id = asset_label
        else:
            asset_id = ""

        rows.append({"asset_id": asset_id, "weight_pct": float(weight or 0.0)})

    return rows


def _row_weight(value: Any) -> float:
    if value is None or pd.isna(value):
        return 0.0
    return float(value or 0.0)


def allocation_health(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    copied_rows = [dict(row) for row in rows]
    active_rows = portfolio.active_allocations(copied_rows)
    total = round(sum(_row_weight(row.get("weight_pct", 0.0)) for row in rows), 1)

    if not active_rows:
        return {
            "state": "empty",
            "total": total,
            "message": "Select at least one asset and assign it a positive weight.",
        }

    allocation_error_prefixes = (
        "Choose an asset class for every positive-weight row.",
        "Unknown asset class:",
        "Duplicate asset class:",
    )
    allocation_errors = [
        error
        for error in portfolio.validate_inputs(models.SimulationConfig(), copied_rows)
        if error.startswith(allocation_error_prefixes)
    ]
    if allocation_errors:
        return {
            "state": "invalid",
            "total": total,
            "message": allocation_errors[0],
        }
    if total == 100.0:
        return {
            "state": "ready",
            "total": total,
            "message": "Ready to simulate. Allocation totals 100.0%.",
        }
    if total < 100.0:
        return {
            "state": "under",
            "total": total,
            "message": f"Add {100.0 - total:.1f}% to reach 100.0%.",
        }
    return {
        "state": "over",
        "total": total,
        "message": f"Remove {total - 100.0:.1f}% to reach 100.0%.",
    }


def guided_step(has_result: bool) -> int:
    return 3 if has_result else 2


def snapshot_allocation_rows(rows: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    return [
        {
            "asset_id": str(row.get("asset_id", "") or ""),
            "weight_pct": _row_weight(row.get("weight_pct", 0.0)),
        }
        for row in rows
    ]


def allocation_signature(rows: Sequence[Mapping[str, Any]]) -> tuple[tuple[str, float], ...]:
    return tuple(
        (row["asset_id"], round(float(row["weight_pct"]), 6))
        for row in snapshot_allocation_rows(rows)
    )


def config_signature(config: models.SimulationConfig) -> tuple[tuple[str, Any], ...]:
    return tuple((field.name, getattr(config, field.name)) for field in fields(config))


def run_signature(
    config: models.SimulationConfig,
    rows: Sequence[Mapping[str, Any]],
) -> tuple[tuple[tuple[str, Any], ...], tuple[tuple[str, float], ...]]:
    return (config_signature(config), allocation_signature(rows))


def clear_stale_run_state(
    state: MutableMapping[str, Any],
    current_signature: tuple[tuple[tuple[str, Any], ...], tuple[tuple[str, float], ...]],
) -> bool:
    latest_signature = state.get("latest_run_signature")
    if latest_signature is None or latest_signature == current_signature:
        return False

    state["latest_result"] = None
    state["latest_errors"] = []
    state["latest_run_signature"] = None
    state["latest_run_allocation_rows"] = None
    return True


def ensure_session_state() -> None:
    if "allocation_rows" not in st.session_state:
        st.session_state.allocation_rows = models.default_allocation_rows()
    if "latest_result" not in st.session_state:
        st.session_state.latest_result = None
    if "latest_errors" not in st.session_state:
        st.session_state.latest_errors = []
    if "latest_run_signature" not in st.session_state:
        st.session_state.latest_run_signature = None
    if "latest_run_allocation_rows" not in st.session_state:
        st.session_state.latest_run_allocation_rows = None


def _select_value(label: str, mapping: Mapping[str, Any], value: Any, key: str) -> Any:
    labels = list(mapping.keys())
    current_label = label_from_value(mapping, value)
    selected_label = st.selectbox(
        label,
        labels,
        index=labels.index(current_label),
        key=key,
    )
    return mapping[selected_label]


def _parse_seed(value: str) -> Optional[int]:
    stripped = value.strip()
    if not stripped:
        return None
    try:
        return int(stripped)
    except ValueError:
        st.warning("Seed must be a whole number. Using automatic deterministic seed.")
        return None


def build_config(
    initial_amount: Optional[float] = None,
    cashflow_amount: Optional[float] = None,
    years: Optional[int] = None,
    cashflow_mode: Optional[str] = None,
    cashflow_frequency: Optional[str] = None,
) -> models.SimulationConfig:
    defaults = models.SimulationConfig()

    portfolio_type = _select_value(
        "Portfolio input mode",
        models.PORTFOLIO_TYPES,
        defaults.portfolio_type,
        "portfolio_type",
    )
    inflation_adjusted = st.checkbox(
        "Inflation-adjusted cashflows",
        value=defaults.inflation_adjusted,
        key="inflation_adjusted",
    )
    tax_treatment = _select_value(
        "Tax treatment",
        models.TAX_TREATMENTS,
        defaults.tax_treatment,
        "tax_treatment",
    )
    simulation_model = _select_value(
        "Return assumption set",
        models.SIMULATION_MODELS,
        defaults.simulation_model,
        "simulation_model",
    )
    time_series_model = _select_value(
        "Time-series model",
        models.TIME_SERIES_MODELS,
        defaults.time_series_model,
        "time_series_model",
    )
    risk_free_rate = st.slider(
        "Risk-free rate",
        min_value=-5.0,
        max_value=20.0,
        value=round(defaults.risk_free_rate * 100.0, 1),
        step=0.1,
        format="%.1f%%",
        key="risk_free_rate",
    )
    use_historical_volatility = st.checkbox(
        "Use historical volatility",
        value=defaults.use_historical_volatility,
        key="use_historical_volatility",
    )
    use_historical_correlations = st.checkbox(
        "Use historical correlations",
        value=defaults.use_historical_correlations,
        key="use_historical_correlations",
    )
    sequence_risk = _select_value(
        "Sequence risk",
        models.SEQUENCE_RISK,
        defaults.sequence_risk,
        "sequence_risk",
    )
    inflation_model = _select_value(
        "Inflation model",
        models.INFLATION_MODELS,
        defaults.inflation_model,
        "inflation_model",
    )
    fixed_inflation_rate = st.slider(
        "Fixed inflation rate",
        min_value=-5.0,
        max_value=20.0,
        value=round(defaults.fixed_inflation_rate * 100.0, 1),
        step=0.1,
        format="%.1f%%",
        key="fixed_inflation_rate",
    )
    rebalancing = _select_value(
        "Rebalancing",
        models.REBALANCING,
        defaults.rebalancing,
        "rebalancing",
    )
    intervals = _select_value(
        "Percentile intervals",
        models.INTERVALS,
        defaults.intervals,
        "intervals",
    )
    paths = int(
        st.slider(
            "Simulation paths",
            min_value=500,
            max_value=10_000,
            value=defaults.paths,
            step=500,
            key="paths",
        )
    )
    seed = _parse_seed(
        st.text_input(
            "Random seed",
            value="" if defaults.seed is None else str(defaults.seed),
            key="seed",
        )
    )

    return models.SimulationConfig(
        initial_amount=defaults.initial_amount if initial_amount is None else float(initial_amount),
        cashflow_amount=defaults.cashflow_amount if cashflow_amount is None else float(cashflow_amount),
        years=defaults.years if years is None else int(years),
        portfolio_type=portfolio_type,
        cashflow_mode=defaults.cashflow_mode if cashflow_mode is None else cashflow_mode,
        inflation_adjusted=inflation_adjusted,
        cashflow_frequency=(
            defaults.cashflow_frequency if cashflow_frequency is None else cashflow_frequency
        ),
        tax_treatment=tax_treatment,
        simulation_model=simulation_model,
        time_series_model=time_series_model,
        risk_free_rate=risk_free_rate / 100.0,
        use_historical_volatility=use_historical_volatility,
        use_historical_correlations=use_historical_correlations,
        sequence_risk=sequence_risk,
        inflation_model=inflation_model,
        fixed_inflation_rate=fixed_inflation_rate / 100.0,
        rebalancing=rebalancing,
        intervals=intervals,
        paths=paths,
        seed=seed,
    )


def render_stepper(current_step: int, container: Any = st) -> None:
    steps = ((1, "Plan inputs"), (2, "Asset allocation"), (3, "Simulation results"))
    rendered_steps: list[str] = []
    for number, label in steps:
        classes = ["qc-step"]
        current_attribute = ""
        if number == current_step:
            classes.append("qc-step--active")
            current_attribute = ' aria-current="step"'
        elif number < current_step:
            classes.append("qc-step--done")
        rendered_steps.append(
            f'<div class="{" ".join(classes)}"{current_attribute}>'
            f'<span class="qc-step__number">{number}</span>'
            f'<span class="qc-step__label">{html.escape(label)}</span>'
            "</div>"
        )
    container.markdown(
        '<nav class="qc-stepper" aria-label="Simulation progress">'
        + "".join(rendered_steps)
        + "</nav>",
        unsafe_allow_html=True,
    )


def render_plan_inputs() -> models.SimulationConfig:
    defaults = models.SimulationConfig()

    st.subheader("Plan inputs")
    amount_col, cashflow_col = st.columns(2)
    initial_amount = amount_col.number_input(
        "Initial amount",
        min_value=1.0,
        value=float(defaults.initial_amount),
        step=50_000.0,
        format="%.2f",
        key="initial_amount",
    )
    cashflow_amount = cashflow_col.number_input(
        "Cashflow amount",
        min_value=0.0,
        value=float(defaults.cashflow_amount),
        step=5_000.0,
        format="%.2f",
        key="cashflow_amount",
    )
    years = st.slider(
        "Years",
        min_value=1,
        max_value=60,
        value=defaults.years,
        step=1,
        key="years",
    )

    mode_col, frequency_col = st.columns(2)
    with mode_col:
        cashflow_mode = _select_value(
            "Cashflow mode",
            models.CASHFLOW_MODES,
            defaults.cashflow_mode,
            "cashflow_mode",
        )
    with frequency_col:
        cashflow_frequency = _select_value(
            "Cashflow frequency",
            models.FREQUENCIES,
            defaults.cashflow_frequency,
            "cashflow_frequency",
        )

    with st.expander("Advanced configuration", expanded=False):
        config = build_config(
            initial_amount=initial_amount,
            cashflow_amount=cashflow_amount,
            years=years,
            cashflow_mode=cashflow_mode,
            cashflow_frequency=cashflow_frequency,
        )

    return config


def _render_allocation_health(rows: Sequence[Mapping[str, Any]]) -> None:
    health = allocation_health(rows)
    state = health["state"]
    st.markdown(
        f'<div class="qc-health qc-health--{state}" role="status">'
        f'<span class="qc-health__label">{html.escape(str(state).title())}</span>'
        f'<strong>{health["total"]:.1f}%</strong>'
        f'<p>{html.escape(str(health["message"]))}</p>'
        "</div>",
        unsafe_allow_html=True,
    )


def render_allocation_builder() -> tuple[list[dict[str, Any]], bool]:
    st.subheader("Asset allocation")

    editor_frame = pd.DataFrame(rows_to_editor_data(st.session_state.allocation_rows))
    edited_data = st.data_editor(
        editor_frame,
        use_container_width=True,
        hide_index=True,
        num_rows="dynamic",
        column_config={
            EDITOR_ASSET_COLUMN: st.column_config.SelectboxColumn(
                EDITOR_ASSET_COLUMN,
                options=[""] + list(models.ASSET_OPTIONS.keys()),
                required=False,
            ),
            EDITOR_WEIGHT_COLUMN: st.column_config.NumberColumn(
                EDITOR_WEIGHT_COLUMN,
                min_value=0.0,
                max_value=100.0,
                step=0.1,
                format="%.1f",
            ),
        },
        key="allocation_editor",
    )
    st.session_state.allocation_rows = editor_data_to_rows(edited_data)
    _render_allocation_health(st.session_state.allocation_rows)

    add_col, normalize_col = st.columns(2)
    if add_col.button("Add asset", use_container_width=True, key="add_asset"):
        st.session_state.allocation_rows = [
            dict(row) for row in st.session_state.allocation_rows
        ] + [{"asset_id": "", "weight_pct": 0.0}]
        st.rerun()
    if normalize_col.button(
        "Normalize",
        use_container_width=True,
        key="normalize_allocation",
    ):
        st.session_state.allocation_rows = portfolio.normalize_allocations(
            st.session_state.allocation_rows
        )
        st.rerun()
    run_requested = st.button(
        "Run simulation",
        type="primary",
        use_container_width=True,
        key="run_simulation",
    )

    return st.session_state.allocation_rows, run_requested


def _render_kpis(result: models.SimulationResult) -> None:
    kpi_1, kpi_2, kpi_3, kpi_4 = st.columns(4)
    kpi_1.metric("Survival", fmt_pct(result.survival_rate))
    kpi_2.metric("Median ending value", fmt_money(result.median_terminal))
    kpi_3.metric("P10 ending value", fmt_money(result.p10_terminal))
    kpi_4.metric("P90 ending value", fmt_money(result.p90_terminal))


def _render_risk_kpis(result: models.SimulationResult) -> None:
    risk_1, risk_2, risk_3 = st.columns(3)
    risk_1.metric("Tail value P5", fmt_money(result.tail_value))
    risk_2.metric("Median drawdown", fmt_pct(result.median_drawdown))
    failure = (
        "None"
        if result.median_failure is None
        else f"Year {result.median_failure:.0f}"
    )
    risk_3.metric("Median failure", failure)


def _render_inspection_checklist(
    config: models.SimulationConfig,
    rows: Sequence[Mapping[str, Any]],
) -> None:
    active_rows = portfolio.active_allocations([dict(row) for row in rows])
    total_allocation = sum(float(row.get("weight_pct", 0.0) or 0.0) for row in rows)
    profile = portfolio.interval_profile(config.intervals)
    annual_cashflow = portfolio.annual_cashflow(config)

    st.subheader("Inspection checklist")
    st.markdown(
        "\n".join(
            [
                f"- Active assets: {len(active_rows)}",
                f"- Allocation total: {total_allocation:.1f}%",
                f"- Annual cashflow impact: {fmt_money(annual_cashflow)}",
                f"- Paths: {config.paths:,}",
                f"- Intervals: {profile['outer_label']} and {profile['inner_label']}",
            ]
        )
    )


def render_results(
    config: models.SimulationConfig,
    allocation_rows: Sequence[Mapping[str, Any]],
    run_requested: bool,
) -> None:
    st.subheader("Simulation results")
    current_signature = run_signature(config, allocation_rows)
    if not run_requested:
        clear_stale_run_state(st.session_state, current_signature)

    if run_requested:
        errors = portfolio.validate_inputs(config, [dict(row) for row in allocation_rows])
        st.session_state.latest_run_signature = current_signature
        st.session_state.latest_run_allocation_rows = snapshot_allocation_rows(allocation_rows)
        st.session_state.latest_errors = errors
        if errors:
            st.session_state.latest_result = None
        else:
            with st.spinner("Running simulation..."):
                st.session_state.latest_result = simulation.run_simulation(
                    config,
                    allocation_rows,
                )

    if st.session_state.latest_errors:
        for error in st.session_state.latest_errors:
            st.error(error)
        return

    result = st.session_state.latest_result
    if result is None:
        st.markdown(
            """
<section class="qc-empty-state" aria-labelledby="qc-empty-state-title">
  <span>Step 3</span>
  <h3 id="qc-empty-state-title">Results will appear here</h3>
  <p>Review the allocation, then run the simulation.</p>
</section>
""",
            unsafe_allow_html=True,
        )
        return

    _render_kpis(result)
    st.plotly_chart(charts.build_fan_chart(result), use_container_width=True)
    with st.expander("More risk details", expanded=False):
        _render_risk_kpis(result)
        st.plotly_chart(charts.build_terminal_distribution(result), use_container_width=True)
        run_rows = st.session_state.latest_run_allocation_rows or snapshot_allocation_rows(
            allocation_rows
        )
        _render_inspection_checklist(result.config, run_rows)


def main() -> None:
    st.set_page_config(
        page_title="QuantCorner Monte Carlo Lab",
        page_icon="QC",
        layout="wide",
    )
    ensure_session_state()
    st.markdown(styles.QUANTCORNER_CSS, unsafe_allow_html=True)
    st.markdown(
        """
<section class="qc-hero">
  <h1>QuantCorner Monte Carlo Lab</h1>
  <p>Multi-asset allocation simulator for retirement and portfolio drawdown scenarios.</p>
</section>
""",
        unsafe_allow_html=True,
    )

    stepper = st.empty()
    render_stepper(guided_step(st.session_state.latest_result is not None), stepper)

    plan_col, allocation_col, results_col = st.columns(
        GUIDED_COLUMN_WIDTHS,
        gap="large",
    )
    with plan_col:
        config = render_plan_inputs()
    with allocation_col:
        allocation_rows, run_requested = render_allocation_builder()
    with results_col:
        render_results(config, allocation_rows, run_requested)

    render_stepper(guided_step(st.session_state.latest_result is not None), stepper)

    st.caption(
        "Research tool only. Outputs are scenario simulations based on assumptions, "
        "not predictions or investment advice."
    )


if __name__ == "__main__":
    main()
