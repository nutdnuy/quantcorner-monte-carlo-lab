from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_streamlit_cloud_uses_supported_python_runtime() -> None:
    runtime_file = PROJECT_ROOT / "runtime.txt"

    assert runtime_file.read_text(encoding="utf-8").strip() == "python-3.11"
