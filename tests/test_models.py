from qc_monte_carlo.models import (
    ASSET_UNIVERSE,
    DEFAULT_ALLOCATION_ROWS,
    SimulationConfig,
    asset_options,
)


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


def test_default_allocation_starts_with_five_rows():
    assert DEFAULT_ALLOCATION_ROWS == [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
        {"asset_id": "", "weight_pct": 0.0},
        {"asset_id": "", "weight_pct": 0.0},
        {"asset_id": "", "weight_pct": 0.0},
    ]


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


def test_asset_options_are_name_to_id_pairs_for_streamlit_selectboxes():
    options = asset_options()
    assert options["Total Stock Market (US)"] == "us_stock"
    assert options["Treasury Notes (10Y)"] == "treasury_notes"
    assert options["Cash / T-Bills"] == "cash"
