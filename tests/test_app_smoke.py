from pathlib import Path
import importlib.util


def test_streamlit_app_exports_main():
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    spec = importlib.util.spec_from_file_location("streamlit_monte_carlo_app", app_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert callable(module.main)
