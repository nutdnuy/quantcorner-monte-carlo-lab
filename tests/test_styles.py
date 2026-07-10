from qc_monte_carlo import styles


def _css() -> str:
    return styles.QUANTCORNER_CSS


def _rule_body(css: str, selector: str) -> str:
    assert selector in css, f"Missing CSS selector: {selector}"
    selector_start = css.index(selector)
    block_start = css.index("{", selector_start)
    block_end = css.index("}", block_start)
    return css[block_start + 1 : block_end]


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


def test_primary_button_labels_remain_black_in_interaction_states() -> None:
    css = _css()
    normal_css = _rule_body(
        css,
        '[data-testid="stBaseButton-primary"],\n[data-testid="baseButton-primary"]',
    )
    interaction_css = _rule_body(
        css,
        '[data-testid="stBaseButton-primary"]:hover,\n'
        '[data-testid="stBaseButton-primary"]:focus',
    )

    assert "background: var(--qc-primary);" in normal_css
    assert "color: #000000;" in normal_css
    assert "background: var(--qc-primary-variant);" in interaction_css
    assert "color: #000000;" in interaction_css

    for state in ("", ":hover", ":focus"):
        button_selector = f'[data-testid="stBaseButton-primary"]{state}'
        for descendant in ("p", "span"):
            label_selector = f"{button_selector} {descendant}"
            assert "color: #000000;" in _rule_body(css, label_selector)


def test_keyboard_focus_ring_uses_signature_green() -> None:
    css = _css()
    focus_css = _rule_body(
        css,
        ':where(button, a, input, textarea, select, [role="button"], [role="slider"]):focus-visible',
    )

    assert "outline: 2px solid var(--qc-primary);" in focus_css
    assert "outline-offset: 2px;" in focus_css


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


def test_quantcorner_css_styles_guided_stepper_states() -> None:
    css = _css()

    for selector in (
        ".qc-stepper",
        ".qc-step",
        ".qc-step--active",
        ".qc-step--done",
        ".qc-step__number",
        ".qc-step__label",
    ):
        assert selector in css


def test_quantcorner_css_styles_all_allocation_health_states() -> None:
    css = _css()

    assert ".qc-health" in css
    assert ".qc-health__label" in css
    for state in ("ready", "invalid", "under", "over", "empty"):
        assert f".qc-health--{state}" in css


def test_quantcorner_css_composes_results_empty_state() -> None:
    css = _css()

    assert ".qc-empty-state" in css
    assert ".qc-empty-state h3" in css
    assert ".qc-empty-state p" in css


def test_quantcorner_css_has_keyboard_focus_and_press_feedback() -> None:
    css = _css()

    assert ":focus-visible" in css
    assert ":active" in css
    assert "outline" in css
    assert "transform" in css


def test_quantcorner_css_has_guided_mobile_treatment() -> None:
    css = _css()
    mobile_css = css[css.index("@media (max-width: 768px)") :]

    assert ".qc-stepper" in mobile_css
    assert ".qc-step" in mobile_css
    assert '[data-testid="column"]' not in css
    assert "overflow" in mobile_css


def test_workspace_columns_stack_through_1440_with_current_hooks() -> None:
    css = _css()
    assert "@media (max-width: 1440px)" in css
    workspace_start = css.index("@media (max-width: 1440px)")
    workspace_css = css[workspace_start : css.index("@media (max-width: 768px)")]
    desktop_css = css[:workspace_start]

    assert '[data-testid="column"]' not in css
    assert '[data-testid="stHorizontalBlock"] {' not in desktop_css
    assert (
        '[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(3))'
        ':has(> [data-testid="stColumn"] [data-testid="stNumberInput"])'
        in workspace_css
    )
    assert 'width: 100%;' in workspace_css


def test_nonstacked_workspace_stacks_only_narrow_plan_control_rows() -> None:
    css = _css()
    assert "@media (min-width: 1441px)" in css
    desktop_controls_css = css[css.index("@media (min-width: 1441px)") :]

    assert '[data-testid="stNumberInput"]' in desktop_controls_css
    assert '[data-testid="stSelectbox"]' in desktop_controls_css
    assert '> [data-testid="stColumn"]' in desktop_controls_css
    assert ":not(" in desktop_controls_css
    assert ':has(> [data-testid="stColumn"]:nth-child(3))' in desktop_controls_css
    assert "flex: 1 1 100%;" in desktop_controls_css


def test_rendered_slider_active_parts_use_signature_green() -> None:
    css = _css()
    track_css = _rule_body(
        css,
        '[data-testid="stSlider"] [data-baseweb="slider"] > div > div',
    )
    value_css = _rule_body(css, '[data-testid="stSliderThumbValue"]')

    assert "--qc-slider-active-filter:" in css
    assert "filter: var(--qc-slider-active-filter);" in track_css
    assert "color: var(--qc-primary);" in value_css
    assert "rgb(255, 75, 75)" not in track_css
    assert "rgb(255, 75, 75)" not in value_css


def test_rendered_checked_checkbox_indicator_uses_signature_green() -> None:
    css = _css()
    checked_css = _rule_body(
        css,
        '[data-testid="stCheckbox"] '
        'label[data-baseweb="checkbox"]:has(input:checked) > span',
    )

    assert "background-color: var(--qc-primary);" in checked_css
    assert "border-color: var(--qc-primary);" in checked_css
    assert "rgb(255, 75, 75)" not in checked_css


def test_desktop_select_values_use_readable_compact_type() -> None:
    css = _css()
    select_css = _rule_body(
        css,
        '[data-testid="stSelectbox"] [data-baseweb="select"] div',
    )

    assert "font-size: 0.875rem;" in select_css


def test_mobile_numeric_inputs_use_at_least_sixteen_pixel_type() -> None:
    css = _css()
    mobile_css = css[css.index("@media (max-width: 768px)") :]

    numeric_input_css = _rule_body(
        mobile_css,
        '[data-testid="stNumberInput"] input',
    )
    assert "font-size: 1rem;" in numeric_input_css


def test_quantcorner_css_keeps_numeric_inputs_compact_and_tabular() -> None:
    css = _css()

    assert '[data-testid="stNumberInput"] input {' in css
    number_input_css = css[css.index('[data-testid="stNumberInput"] input {') :]
    assert "font-family: var(--qc-font-mono);" in number_input_css[:240]
    assert "font-variant-numeric: tabular-nums;" in number_input_css[:240]
