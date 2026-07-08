from pathlib import Path
import importlib.util

import pandas as pd


def load_app_module():
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    spec = importlib.util.spec_from_file_location("streamlit_monte_carlo_app", app_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_streamlit_app_exports_main():
    module = load_app_module()
    assert callable(module.main)


def test_label_from_value_finds_user_facing_label():
    module = load_app_module()
    mapping = {"Forecasted Returns": "forecasted", "Historical-like Returns": "historical"}
    assert module.label_from_value(mapping, "historical") == "Historical-like Returns"


def test_rows_to_editor_data_uses_asset_names():
    module = load_app_module()
    rows = [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
    ]

    assert module.rows_to_editor_data(rows) == [
        {"Asset Class": "Total Stock Market (US)", "Weight %": 60.0},
        {"Asset Class": "Treasury Notes (10Y)", "Weight %": 40.0},
    ]


def test_editor_data_to_rows_uses_asset_ids():
    module = load_app_module()
    data = pd.DataFrame(
        [
            {"Asset Class": "Total Stock Market (US)", "Weight %": 60.0},
            {"Asset Class": "Treasury Notes (10Y)", "Weight %": 40.0},
            {"Asset Class": "", "Weight %": 0.0},
        ]
    )

    assert module.editor_data_to_rows(data) == [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
        {"asset_id": "", "weight_pct": 0.0},
    ]
