from qc_monte_carlo.models import SimulationConfig
from qc_monte_carlo.simulation import corr_for, run_simulation


DEFAULT_ROWS = [
    {"asset_id": "us_stock", "weight_pct": 60.0},
    {"asset_id": "treasury_notes", "weight_pct": 40.0},
]


def test_corr_for_uses_static_prototype_relationships():
    assert corr_for("us_stock", "us_stock", True) == 1.0
    assert corr_for("us_stock", "treasury_notes", True) == -0.05
    assert corr_for("us_stock", "treasury_notes", False) == 0.12
    assert corr_for("cash", "gold", True) == 0.04


def test_run_simulation_is_deterministic_with_seed():
    config = SimulationConfig(paths=300, seed=123)
    first = run_simulation(config, DEFAULT_ROWS)
    second = run_simulation(config, DEFAULT_ROWS)
    assert first.survival_rate == second.survival_rate
    assert first.median_terminal == second.median_terminal
    assert first.bands[-1].p50 == second.bands[-1].p50
    assert len(first.bands) == 31
    assert len(first.terminal) == 300
    assert 0.0 <= first.survival_rate <= 1.0
    assert first.max_y >= config.initial_amount


def test_wide_interval_percentiles_are_available_in_bands():
    result = run_simulation(SimulationConfig(paths=200, seed=77, intervals="wide"), DEFAULT_ROWS)
    final_band = result.bands[-1].as_dict()
    assert set(["p05", "p10", "p20", "p25", "p40", "p50", "p60", "p75", "p80", "p90", "p95"]).issubset(final_band)
    assert final_band["p05"] <= final_band["p50"] <= final_band["p95"]


def test_monthly_withdrawal_is_harsher_than_annual_withdrawal():
    annual = run_simulation(SimulationConfig(paths=300, seed=99, cashflow_frequency="annually"), DEFAULT_ROWS)
    monthly = run_simulation(SimulationConfig(paths=300, seed=99, cashflow_frequency="monthly"), DEFAULT_ROWS)
    assert monthly.median_terminal <= annual.median_terminal
    assert monthly.survival_rate <= annual.survival_rate


def test_contribution_mode_improves_terminal_value():
    withdraw = run_simulation(SimulationConfig(paths=300, seed=101, cashflow_mode="withdraw"), DEFAULT_ROWS)
    contribute = run_simulation(SimulationConfig(paths=300, seed=101, cashflow_mode="contribute"), DEFAULT_ROWS)
    assert contribute.median_terminal > withdraw.median_terminal


def test_no_historical_correlations_changes_result():
    historical = run_simulation(SimulationConfig(paths=300, seed=105, use_historical_correlations=True), DEFAULT_ROWS)
    low_corr = run_simulation(SimulationConfig(paths=300, seed=105, use_historical_correlations=False), DEFAULT_ROWS)
    assert low_corr.p90_terminal != historical.p90_terminal
