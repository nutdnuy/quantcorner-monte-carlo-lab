import pytest

from qc_monte_carlo.models import SimulationConfig
from qc_monte_carlo.portfolio import (
    active_allocations,
    annual_cashflow,
    interval_profile,
    normalize_allocations,
    validate_inputs,
)


def test_active_allocations_filters_empty_rows_and_preserves_weights():
    rows = [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
        {"asset_id": "", "weight_pct": 0.0},
    ]
    assert active_allocations(rows) == [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
    ]


def test_normalize_allocations_rounds_last_row_to_total_100():
    rows = [
        {"asset_id": "us_stock", "weight_pct": 70.0},
        {"asset_id": "treasury_notes", "weight_pct": 20.0},
        {"asset_id": "", "weight_pct": 0.0},
    ]
    normalized = normalize_allocations(rows)
    assert normalized[0]["weight_pct"] == 77.8
    assert normalized[1]["weight_pct"] == 22.2
    assert normalized[2]["weight_pct"] == 0.0
    assert round(sum(row["weight_pct"] for row in normalized), 1) == 100.0


def test_normalize_allocations_uses_last_active_row_position_for_duplicates():
    rows = [
        {"asset_id": "us_stock", "weight_pct": 50.0},
        {"asset_id": "treasury_notes", "weight_pct": 25.0},
        {"asset_id": "us_stock", "weight_pct": 25.0},
    ]
    normalized = normalize_allocations(rows)
    assert [row["weight_pct"] for row in normalized] == [50.0, 25.0, 25.0]
    assert round(sum(row["weight_pct"] for row in normalized), 1) == 100.0


def test_validate_inputs_accepts_default_reference_case():
    config = SimulationConfig()
    rows = [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
    ]
    assert validate_inputs(config, rows) == []


def test_validate_inputs_reports_all_actionable_errors():
    config = SimulationConfig(initial_amount=-1, cashflow_amount=300_000, years=90, risk_free_rate=0.35)
    rows = [
        {"asset_id": "us_stock", "weight_pct": 80.0},
        {"asset_id": "us_stock", "weight_pct": 20.0},
        {"asset_id": "", "weight_pct": 5.0},
    ]
    errors = validate_inputs(config, rows)
    assert "Initial amount must be greater than 0." in errors
    assert "Years must be between 1 and 60." in errors
    assert "Risk-free rate must be between -5% and 20%." in errors
    assert "Withdrawal amount is above 20% of initial amount." in errors
    assert "Choose an asset class for every positive-weight row." in errors
    assert "Duplicate asset class: Total Stock Market (US)." in errors
    assert "Asset allocation must total 100.0%; current total is 105.0%." in errors


def test_validate_inputs_reports_unknown_asset_ids_instead_of_raising():
    config = SimulationConfig()
    rows = [{"asset_id": "unknown_asset", "weight_pct": 100.0}]
    assert validate_inputs(config, rows) == ["Unknown asset class: unknown_asset."]


def test_annual_cashflow_converts_frequency_and_direction():
    assert annual_cashflow(SimulationConfig(cashflow_amount=10_000, cashflow_frequency="annually")) == 10_000
    assert annual_cashflow(SimulationConfig(cashflow_amount=10_000, cashflow_frequency="quarterly")) == 40_000
    assert annual_cashflow(SimulationConfig(cashflow_amount=10_000, cashflow_frequency="monthly")) == 120_000
    assert annual_cashflow(SimulationConfig(cashflow_amount=10_000, cashflow_mode="contribute")) == -10_000
    assert annual_cashflow(SimulationConfig(cashflow_amount=10_000, cashflow_mode="none")) == 0


def test_annual_cashflow_rejects_unsupported_frequency_and_mode():
    with pytest.raises(ValueError) as frequency_error:
        annual_cashflow(SimulationConfig(cashflow_frequency="weekly"))
    assert str(frequency_error.value) == "Unsupported cashflow frequency: weekly."

    with pytest.raises(ValueError) as mode_error:
        annual_cashflow(SimulationConfig(cashflow_mode="rebalance"))
    assert str(mode_error.value) == "Unsupported cashflow mode: rebalance."


@pytest.mark.parametrize(
    ("value", "outer", "inner"),
    [
        ("defaults", "P10-P90", "P25-P75"),
        ("wide", "P5-P95", "P20-P80"),
        ("narrow", "P20-P80", "P40-P60"),
        ("tail", "P5-P95", "P10-P90"),
    ],
)
def test_interval_profile_labels(value, outer, inner):
    profile = interval_profile(value)
    assert profile["outer_label"] == outer
    assert profile["inner_label"] == inner
