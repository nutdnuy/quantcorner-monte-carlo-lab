from pathlib import Path
import importlib.util
import os
import subprocess
import sys

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_app_module():
    app_path = PROJECT_ROOT / "app.py"
    spec = importlib.util.spec_from_file_location("streamlit_monte_carlo_app", app_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_streamlit_app_exports_main():
    module = load_app_module()
    assert callable(module.main)


def test_app_imports_from_project_root_without_pythonpath():
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    result = subprocess.run(
        [sys.executable, "-c", "import app; print(callable(app.main))"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert result.stdout.strip().endswith("True")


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


def test_allocation_health_is_empty_without_active_assets():
    module = load_app_module()

    health = module.allocation_health(
        [
            {"asset_id": "", "weight_pct": 0.0},
            {"asset_id": "us_stock", "weight_pct": 0.0},
        ]
    )

    assert health == {
        "state": "empty",
        "total": 0.0,
        "message": "Select at least one asset and assign it a positive weight.",
    }


def test_allocation_health_is_ready_at_editor_precision():
    module = load_app_module()

    health = module.allocation_health(
        [
            {"asset_id": "us_stock", "weight_pct": 60.04},
            {"asset_id": "treasury_notes", "weight_pct": 39.96},
        ]
    )

    assert health == {
        "state": "ready",
        "total": 100.0,
        "message": "Ready to simulate. Allocation totals 100.0%.",
    }


def test_allocation_health_guides_under_allocation():
    module = load_app_module()

    health = module.allocation_health(
        [{"asset_id": "us_stock", "weight_pct": 87.3}]
    )

    assert health == {
        "state": "under",
        "total": 87.3,
        "message": "Add 12.7% to reach 100.0%.",
    }


def test_allocation_health_guides_over_allocation():
    module = load_app_module()

    health = module.allocation_health(
        [
            {"asset_id": "us_stock", "weight_pct": 70.0},
            {"asset_id": "treasury_notes", "weight_pct": 35.4},
        ]
    )

    assert health == {
        "state": "over",
        "total": 105.4,
        "message": "Remove 5.4% to reach 100.0%.",
    }


def test_guided_step_moves_to_results_after_a_successful_run():
    module = load_app_module()

    assert module.guided_step(has_result=False) == 2
    assert module.guided_step(has_result=True) == 3


def test_run_signature_tracks_config_and_allocation_changes():
    module = load_app_module()
    rows = [
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
    ]
    base_signature = module.run_signature(module.models.SimulationConfig(), rows)

    assert base_signature != module.run_signature(
        module.models.SimulationConfig(years=31),
        rows,
    )
    assert base_signature != module.run_signature(
        module.models.SimulationConfig(),
        [
            {"asset_id": "us_stock", "weight_pct": 50.0},
            {"asset_id": "treasury_notes", "weight_pct": 50.0},
        ],
    )


def test_snapshot_allocation_rows_returns_independent_copy():
    module = load_app_module()
    rows = [{"asset_id": "us_stock", "weight_pct": 60.0}]
    snapshot = module.snapshot_allocation_rows(rows)

    rows[0]["weight_pct"] = 5.0

    assert snapshot == [{"asset_id": "us_stock", "weight_pct": 60.0}]


def test_clear_stale_run_state_preserves_matching_state():
    module = load_app_module()
    rows = [{"asset_id": "us_stock", "weight_pct": 100.0}]
    signature = module.run_signature(module.models.SimulationConfig(), rows)
    result = object()
    state = {
        "latest_run_signature": signature,
        "latest_result": result,
        "latest_errors": ["previous error"],
        "latest_run_allocation_rows": rows,
    }

    assert module.clear_stale_run_state(state, signature) is False
    assert state["latest_result"] is result
    assert state["latest_errors"] == ["previous error"]
    assert state["latest_run_allocation_rows"] == rows


def test_clear_stale_run_state_clears_changed_inputs():
    module = load_app_module()
    rows = [{"asset_id": "us_stock", "weight_pct": 100.0}]
    stale_signature = module.run_signature(module.models.SimulationConfig(years=20), rows)
    current_signature = module.run_signature(module.models.SimulationConfig(years=30), rows)
    state = {
        "latest_run_signature": stale_signature,
        "latest_result": object(),
        "latest_errors": ["Asset allocation must total 100.0%; current total is 90.0%."],
        "latest_run_allocation_rows": rows,
    }

    assert module.clear_stale_run_state(state, current_signature) is True
    assert state["latest_result"] is None
    assert state["latest_errors"] == []
    assert state["latest_run_signature"] is None
    assert state["latest_run_allocation_rows"] is None
