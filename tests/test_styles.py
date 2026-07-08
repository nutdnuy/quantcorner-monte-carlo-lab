from qc_monte_carlo import styles


def _css() -> str:
    return styles.QUANTCORNER_CSS


def test_quantcorner_css_uses_official_dark_base_and_green_signature() -> None:
    css = _css()

    assert "#121212" in css
    assert "#69F0AE" in css or "#69f0ae" in css


def test_quantcorner_css_keeps_legacy_dark_token_ambient_only() -> None:
    css = _css()

    assert "--qc-ambient: #060a09;" in css
    assert "--qc-bg: #060a09;" not in css
    assert "background: #060a09" not in css


def test_quantcorner_css_styles_hero_and_typography() -> None:
    css = _css()

    assert ".qc-hero" in css
    assert "font-family" in css
    assert "font-variant-numeric: tabular-nums" in css


def test_quantcorner_css_targets_streamlit_metrics() -> None:
    css = _css()

    assert '[data-testid="stMetric"]' in css
    assert '[data-testid="stMetricLabel"]' in css
    assert '[data-testid="stMetricValue"]' in css


def test_quantcorner_css_targets_current_streamlit_button_hooks() -> None:
    css = _css()
    safe_secondary_fallback = (
        '.stButton > button:not([data-testid="stBaseButton-primary"])'
        ':not([data-testid="baseButton-primary"])'
    )

    assert '[data-testid="stBaseButton-primary"]' in css
    assert '[data-testid="stBaseButton-secondary"]' in css
    assert safe_secondary_fallback in css
    assert '.stButton > button:not([data-testid="baseButton-primary"]) {' not in css
    assert '.stButton > button:not([data-testid="baseButton-primary"]):hover' not in css


def test_quantcorner_css_uses_generic_streamlit_alert_styling() -> None:
    css = _css()

    assert '[data-testid="stAlert"]' in css
    assert '[data-testid="stAlert"][kind=' not in css


def test_quantcorner_css_targets_streamlit_dataframe_and_data_editor() -> None:
    css = _css()

    assert '[data-testid="stDataFrame"]' in css
    assert '[data-testid="stDataEditor"]' in css
    assert ".stDataFrame" in css
    assert ".stDataEditor" in css
    assert ".glideDataEditor" in css
