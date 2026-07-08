import pytest

import qc_monte_carlo as qc
import qc_monte_carlo.models as model_module
from qc_monte_carlo.models import (
    ASSET_OPTIONS,
    ASSET_UNIVERSE,
    CASHFLOW_MODES,
    DEFAULT_ALLOCATION_ROWS,
    FREQUENCIES,
    INFLATION_MODELS,
    INTERVALS,
    PORTFOLIO_TYPES,
    REBALANCING,
    SEQUENCE_RISK,
    SIMULATION_MODELS,
    TAX_TREATMENTS,
    TIME_SERIES_MODELS,
    YES_NO,
    PercentileBand,
    SimulationConfig,
    SimulationResult,
    asset_by_id,
    asset_options,
    default_allocation_rows,
)


EXPECTED_DEFAULT_ALLOCATION_ROWS = [
    {"asset_id": "us_stock", "weight_pct": 60.0},
    {"asset_id": "treasury_notes", "weight_pct": 40.0},
    {"asset_id": "", "weight_pct": 0.0},
    {"asset_id": "", "weight_pct": 0.0},
    {"asset_id": "", "weight_pct": 0.0},
]

PERCENTILE_BAND_VALUES = {
    "year": 0.0,
    "p05": 80.0,
    "p10": 90.0,
    "p20": 95.0,
    "p25": 97.0,
    "p40": 99.0,
    "p50": 100.0,
    "p60": 101.0,
    "p75": 103.0,
    "p80": 105.0,
    "p90": 110.0,
    "p95": 120.0,
}

PERCENTILE_BAND_KEYS = [
    "year",
    "p05",
    "p10",
    "p20",
    "p25",
    "p40",
    "p50",
    "p60",
    "p75",
    "p80",
    "p90",
    "p95",
]


def make_percentile_band(**overrides: float) -> PercentileBand:
    return PercentileBand(**(PERCENTILE_BAND_VALUES | overrides))


def test_asset_universe_matches_static_prototype():
    ids = [asset.id for asset in ASSET_UNIVERSE]
    assert ids == [
        "us_stock",
        "intl_stock",
        "em_stock",
        "treasury_notes",
        "tips",
        "corp_bonds",
        "reit",
        "gold",
        "commodities",
        "cash",
    ]
    assert ASSET_UNIVERSE[0].name == "Total Stock Market (US)"
    assert ASSET_UNIVERSE[3].name == "Treasury Notes (10Y)"
    assert ASSET_UNIVERSE[0].mu == 0.074
    assert ASSET_UNIVERSE[3].vol == 0.065


def test_shared_asset_universe_is_immutable():
    assert isinstance(ASSET_UNIVERSE, tuple)
    with pytest.raises(AttributeError):
        ASSET_UNIVERSE.append(asset_by_id("cash"))


def test_default_allocation_starts_with_five_rows():
    assert default_allocation_rows() == EXPECTED_DEFAULT_ALLOCATION_ROWS
    assert [dict(row) for row in DEFAULT_ALLOCATION_ROWS] == EXPECTED_DEFAULT_ALLOCATION_ROWS


def test_default_allocation_rows_are_read_only_but_can_make_ui_copies():
    rows = default_allocation_rows()
    rows[0]["weight_pct"] = 55.0

    assert default_allocation_rows()[0]["weight_pct"] == 60.0
    assert dict(DEFAULT_ALLOCATION_ROWS[0]) == EXPECTED_DEFAULT_ALLOCATION_ROWS[0]

    with pytest.raises(TypeError):
        DEFAULT_ALLOCATION_ROWS[0]["weight_pct"] = 55.0
    with pytest.raises(AttributeError):
        DEFAULT_ALLOCATION_ROWS.append({"asset_id": "cash", "weight_pct": 1.0})


def test_default_simulation_config_matches_reference_setup():
    config = SimulationConfig()
    assert config.initial_amount == 1_000_000
    assert config.cashflow_amount == 45_000
    assert config.years == 30
    assert config.cashflow_mode == "withdraw"
    assert config.cashflow_frequency == "annually"
    assert config.inflation_adjusted is True
    assert config.simulation_model == "forecasted"
    assert config.time_series_model == "normal"
    assert config.risk_free_rate == 0.037
    assert config.sequence_risk == "none"
    assert config.intervals == "defaults"


def test_default_simulation_config_values_exist_in_option_maps():
    config = SimulationConfig()
    assert config.portfolio_type in PORTFOLIO_TYPES.values()
    assert config.cashflow_mode in CASHFLOW_MODES.values()
    assert config.cashflow_frequency in FREQUENCIES.values()
    assert config.tax_treatment in TAX_TREATMENTS.values()
    assert config.simulation_model in SIMULATION_MODELS.values()
    assert config.time_series_model in TIME_SERIES_MODELS.values()
    assert config.inflation_adjusted in YES_NO.values()
    assert config.sequence_risk in SEQUENCE_RISK.values()
    assert config.inflation_model in INFLATION_MODELS.values()
    assert config.rebalancing in REBALANCING.values()
    assert config.intervals in INTERVALS.values()


def test_asset_options_are_name_to_id_pairs_for_streamlit_selectboxes():
    options = asset_options()
    assert options["Total Stock Market (US)"] == "us_stock"
    assert options["Treasury Notes (10Y)"] == "treasury_notes"
    assert options["Cash / T-Bills"] == "cash"


def test_asset_options_return_fresh_mutable_copies():
    options = asset_options()
    options["Cash / T-Bills"] = "changed"

    assert ASSET_OPTIONS["Cash / T-Bills"] == "cash"
    assert asset_options()["Cash / T-Bills"] == "cash"


def test_public_option_maps_are_read_only_and_mapping_compatible():
    assert list(PORTFOLIO_TYPES.keys()) == [
        "Asset Classes",
        "Fund / ETF tickers (mock)",
        "Custom forecasts (mock)",
    ]
    assert PORTFOLIO_TYPES["Asset Classes"] == "asset_classes"
    assert list(CASHFLOW_MODES.items())[0] == (
        "Withdraw fixed amount periodically",
        "withdraw",
    )

    with pytest.raises(TypeError):
        ASSET_OPTIONS["New Asset"] = "new"
    with pytest.raises(TypeError):
        PORTFOLIO_TYPES["New Portfolio"] = "new"


def test_asset_by_id_returns_asset_and_raises_for_unknown_ids():
    assert asset_by_id("gold").name == "Gold"
    assert asset_by_id("cash") is ASSET_UNIVERSE[-1]

    with pytest.raises(KeyError, match="Unknown asset id: missing"):
        asset_by_id("missing")


def test_percentile_band_is_immutable():
    band = make_percentile_band()

    with pytest.raises(AttributeError):
        band.p50 = 999.0


def test_percentile_band_as_dict_contains_expected_percentile_keys():
    band = make_percentile_band()
    row = band.as_dict()

    assert list(row.keys()) == PERCENTILE_BAND_KEYS
    assert row == PERCENTILE_BAND_VALUES

    row["p50"] = 999.0
    assert band.p50 == 100.0


def test_simulation_result_uses_tuple_copies_for_sequence_outputs():
    bands = [make_percentile_band()]
    terminal = [90.0, 100.0, 110.0]

    result = SimulationResult(
        config=SimulationConfig(),
        bands=bands,
        terminal=terminal,
        survival_rate=1.0,
        median_terminal=100.0,
        p10_terminal=90.0,
        p90_terminal=110.0,
        tail_value=90.0,
        median_failure=None,
        median_drawdown=0.1,
        max_y=110.0,
    )

    bands.append(make_percentile_band(year=1.0))
    terminal.append(999.0)

    assert result.bands == (make_percentile_band(),)
    assert result.terminal == (90.0, 100.0, 110.0)

    with pytest.raises(AttributeError):
        result.bands.append(make_percentile_band(year=1.0))
    with pytest.raises(AttributeError):
        result.bands[0].p50 = 999.0
    with pytest.raises(AttributeError):
        result.terminal.append(120.0)

    pd = pytest.importorskip("pandas")
    frame = pd.DataFrame(result.band_rows())
    assert frame.loc[0, "p50"] == 100.0


def test_simulation_result_can_coerce_band_mappings_for_call_site_ergonomics():
    result = SimulationResult(
        config=SimulationConfig(),
        bands=[PERCENTILE_BAND_VALUES],
        terminal=[100.0],
        survival_rate=1.0,
        median_terminal=100.0,
        p10_terminal=90.0,
        p90_terminal=110.0,
        tail_value=90.0,
        median_failure=None,
        median_drawdown=0.1,
        max_y=110.0,
    )

    assert result.bands == (make_percentile_band(),)
    assert result.band_rows() == [PERCENTILE_BAND_VALUES]


def test_package_root_exports_complete_model_api():
    expected_exports = [
        "ASSET_OPTIONS",
        "ASSET_UNIVERSE",
        "CASHFLOW_MODES",
        "DEFAULT_ALLOCATION_ROWS",
        "FREQUENCIES",
        "INFLATION_MODELS",
        "INTERVALS",
        "PORTFOLIO_TYPES",
        "REBALANCING",
        "SEQUENCE_RISK",
        "SIMULATION_MODELS",
        "TAX_TREATMENTS",
        "TIME_SERIES_MODELS",
        "YES_NO",
        "AssetClass",
        "PercentileBand",
        "SimulationConfig",
        "SimulationResult",
        "asset_by_id",
        "asset_options",
        "default_allocation_rows",
    ]

    assert qc.__all__ == expected_exports
    for export_name in expected_exports:
        assert getattr(qc, export_name) is getattr(model_module, export_name)
