QUANTCORNER_CSS = """
<style>
:root {
  --qc-bg: #121212;
  --qc-ambient: #060a09;
  --qc-surface-1: #1D1D1D;
  --qc-surface-2: #212121;
  --qc-surface-3: #242424;
  --qc-surface-4: #272727;
  --qc-primary: #69F0AE;
  --qc-primary-variant: #00C853;
  --qc-secondary: #03DAC6;
  --qc-warning: #FFB74D;
  --qc-error: #CF6679;
  --qc-profit: #00E676;
  --qc-loss: #FF5252;
  --qc-text-high: rgba(255, 255, 255, 0.87);
  --qc-text-medium: rgba(255, 255, 255, 0.60);
  --qc-text-disabled: rgba(255, 255, 255, 0.38);
  --qc-border-subtle: rgba(255, 255, 255, 0.08);
  --qc-border-strong: rgba(255, 255, 255, 0.12);
  --qc-green-border: rgba(105, 240, 174, 0.34);
  --qc-green-hover: rgba(105, 240, 174, 0.08);
  --qc-green-focus: rgba(105, 240, 174, 0.22);
  --qc-slider-active-filter: hue-rotate(150deg) saturate(0.48) brightness(1.75);
  --qc-teal-tint: rgba(3, 218, 198, 0.12);
  --qc-font-ui: "Inter", "IBM Plex Sans", "IBM Plex Sans Thai", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --qc-font-mono: "JetBrains Mono", "IBM Plex Mono", "SFMono-Regular", Consolas, monospace;
  --qc-radius-sm: 4px;
  --qc-radius-md: 8px;
}

html,
body,
.stApp,
[data-testid="stAppViewContainer"] {
  background: var(--qc-bg);
  color: var(--qc-text-high);
  font-family: var(--qc-font-ui);
}

body,
.stApp,
.stMarkdown,
.stCaption,
[data-testid="stMarkdownContainer"] {
  font-family: var(--qc-font-ui);
}

* {
  letter-spacing: 0;
}

.stApp {
  color-scheme: dark;
}

[data-testid="stHeader"],
[data-testid="stToolbar"] {
  background: rgba(18, 18, 18, 0.88);
  backdrop-filter: blur(10px);
}

[data-testid="stMainBlockContainer"],
.block-container {
  max-width: 1440px;
  padding-top: 1.5rem;
  padding-bottom: 2.5rem;
}

h1,
h2,
h3,
h4,
h5,
h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
  color: var(--qc-text-high);
  font-family: var(--qc-font-ui);
  font-weight: 650;
  letter-spacing: 0;
}

p,
li,
label,
.stCaption,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
  color: var(--qc-text-medium);
  font-family: var(--qc-font-ui);
}

code,
pre,
kbd,
[data-testid="stCodeBlock"],
[data-testid="stJson"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"],
[data-testid="stMetricDeltaIcon-Up"],
[data-testid="stMetricDeltaIcon-Down"] {
  font-family: var(--qc-font-mono);
  font-variant-numeric: tabular-nums;
}

.qc-hero {
  margin: 0 0 1.5rem;
  padding: 1.5rem 0 1.25rem;
  border-bottom: 1px solid var(--qc-border-subtle);
}

.qc-hero h1 {
  margin: 0;
  color: var(--qc-text-high);
  font-size: 2.25rem;
  line-height: 1.15;
  font-weight: 700;
}

.qc-hero p {
  max-width: 46rem;
  margin: 0.75rem 0 0;
  color: var(--qc-text-medium);
  font-size: 1rem;
  line-height: 1.55;
}

.qc-stepper {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.5rem;
  max-width: 100%;
  margin: 0 0 1.5rem;
  padding: 0.5rem;
  overflow: hidden;
  background: var(--qc-surface-1);
  border: 1px solid var(--qc-border-subtle);
  border-radius: var(--qc-radius-md);
}

.qc-step {
  position: relative;
  display: grid;
  grid-template-columns: 1.75rem minmax(0, 1fr);
  align-items: center;
  gap: 0.625rem;
  min-width: 0;
  min-height: 2.75rem;
  padding: 0.5rem 0.75rem;
  color: var(--qc-text-medium);
  border: 1px solid transparent;
  border-radius: var(--qc-radius-sm);
}

.qc-step__number {
  display: inline-grid;
  place-items: center;
  width: 1.75rem;
  height: 1.75rem;
  color: var(--qc-text-medium);
  background: var(--qc-surface-3);
  border: 1px solid var(--qc-border-strong);
  border-radius: var(--qc-radius-sm);
  font-family: var(--qc-font-mono);
  font-size: 0.75rem;
  font-variant-numeric: tabular-nums;
  font-weight: 700;
}

.qc-step__label {
  min-width: 0;
  overflow-wrap: anywhere;
  color: inherit;
  font-size: 0.8125rem;
  line-height: 1.25;
  font-weight: 600;
}

.qc-step--active {
  color: var(--qc-text-high);
  background: var(--qc-green-hover);
  border-color: var(--qc-green-border);
}

.qc-step--active .qc-step__number {
  color: #000000;
  background: var(--qc-primary);
  border-color: var(--qc-primary);
}

.qc-step--done {
  color: var(--qc-primary);
}

.qc-step--done .qc-step__number {
  color: var(--qc-primary);
  background: var(--qc-green-hover);
  border-color: var(--qc-green-border);
}

[data-testid="stColumn"] h3,
[data-testid="stColumn"] [data-testid="stMarkdownContainer"] h3 {
  margin: 0 0 1rem;
  padding: 0 0 0.625rem;
  border-bottom: 1px solid var(--qc-border-subtle);
  font-size: 1rem;
  line-height: 1.4;
}

[data-testid="stColumn"] > div,
[data-testid="stExpander"],
[data-testid="stForm"],
[data-testid="stStatusWidget"],
[data-testid="stAlert"] {
  border-radius: var(--qc-radius-md);
}

[data-testid="stExpander"] {
  background: var(--qc-surface-1);
  border: 1px solid var(--qc-border-subtle);
}

[data-testid="stExpander"] details summary {
  color: var(--qc-text-high);
  font-family: var(--qc-font-ui);
}

.stButton > button,
[data-testid="stBaseButton-secondary"],
[data-testid="stBaseButton-primary"],
[data-testid="baseButton-secondary"],
[data-testid="baseButton-primary"] {
  min-height: 2.5rem;
  border-radius: var(--qc-radius-sm);
  font-family: var(--qc-font-ui);
  font-size: 0.875rem;
  font-weight: 650;
  letter-spacing: 0;
  transition:
    background-color 120ms ease,
    border-color 120ms ease,
    color 120ms ease,
    transform 80ms ease;
}

:where(button, a, input, textarea, select, [role="button"], [role="slider"]):focus-visible {
  outline: 2px solid var(--qc-primary);
  outline-offset: 2px;
}

.stButton > button:active,
[data-testid="stBaseButton-secondary"]:active,
[data-testid="stBaseButton-primary"]:active,
[data-testid="baseButton-secondary"]:active,
[data-testid="baseButton-primary"]:active {
  transform: translateY(1px);
}

[data-testid="stBaseButton-primary"],
[data-testid="baseButton-primary"] {
  background: var(--qc-primary);
  border: 1px solid var(--qc-primary);
  color: #000000;
}

[data-testid="stBaseButton-primary"] p,
[data-testid="stBaseButton-primary"] span,
[data-testid="baseButton-primary"] p,
[data-testid="baseButton-primary"] span {
  color: #000000;
}

[data-testid="stBaseButton-primary"]:hover,
[data-testid="stBaseButton-primary"]:focus,
[data-testid="baseButton-primary"]:hover,
[data-testid="baseButton-primary"]:focus {
  background: var(--qc-primary-variant);
  border-color: var(--qc-primary-variant);
  color: #000000;
}

[data-testid="stBaseButton-primary"]:hover p,
[data-testid="stBaseButton-primary"]:hover span,
[data-testid="stBaseButton-primary"]:focus p,
[data-testid="stBaseButton-primary"]:focus span,
[data-testid="baseButton-primary"]:hover p,
[data-testid="baseButton-primary"]:hover span,
[data-testid="baseButton-primary"]:focus p,
[data-testid="baseButton-primary"]:focus span {
  color: #000000;
}

[data-testid="stBaseButton-secondary"],
[data-testid="baseButton-secondary"],
.stButton > button:not([data-testid="stBaseButton-primary"]):not([data-testid="baseButton-primary"]) {
  background: var(--qc-surface-2);
  border: 1px solid var(--qc-border-strong);
  color: var(--qc-primary);
}

[data-testid="stBaseButton-secondary"]:hover,
[data-testid="baseButton-secondary"]:hover,
.stButton > button:not([data-testid="stBaseButton-primary"]):not([data-testid="baseButton-primary"]):hover {
  background: var(--qc-surface-3);
  border-color: var(--qc-green-border);
  color: var(--qc-primary);
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] div,
[data-testid="stSlider"] {
  border-radius: var(--qc-radius-sm);
  font-family: var(--qc-font-ui);
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input {
  background: var(--qc-surface-1);
  border-color: var(--qc-border-strong);
  color: var(--qc-text-high);
}

[data-testid="stNumberInput"] input {
  font-family: var(--qc-font-mono);
  font-size: 0.875rem;
  font-variant-numeric: tabular-nums;
  padding-left: 0.5rem;
  padding-right: 0.25rem;
}

[data-testid="stSelectbox"] [data-baseweb="select"] div {
  font-size: 0.875rem;
}

[data-baseweb="select"] > div:focus-within,
[data-baseweb="input"] > div:focus-within,
[data-baseweb="textarea"] > div:focus-within,
[data-testid="stNumberInput"] input:focus,
[data-testid="stTextInput"] input:focus {
  border-color: var(--qc-primary);
  box-shadow: 0 0 0 2px var(--qc-green-focus);
}

[data-testid="stCheckbox"] label,
[data-testid="stSlider"] label,
[data-testid="stSelectbox"] label,
[data-testid="stNumberInput"] label,
[data-testid="stTextInput"] label {
  color: var(--qc-text-medium);
  font-family: var(--qc-font-ui);
}

[data-testid="stSlider"] [role="slider"] {
  background: var(--qc-primary);
  border-color: var(--qc-primary);
}

[data-testid="stSlider"] [data-baseweb="slider"] > div > div {
  filter: var(--qc-slider-active-filter);
}

[data-testid="stSliderThumbValue"] {
  color: var(--qc-primary);
}

[data-testid="stCheckbox"] label[data-baseweb="checkbox"]:has(input:checked) > span {
  background-color: var(--qc-primary);
  border-color: var(--qc-primary);
}

[data-testid="stMetric"] {
  min-width: 0;
  min-height: 6rem;
  padding: 0.75rem;
  overflow: hidden;
  background: var(--qc-surface-1);
  border: 1px solid var(--qc-border-subtle);
  border-radius: var(--qc-radius-md);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
  color: var(--qc-text-medium);
  font-family: var(--qc-font-ui);
  font-size: 0.75rem;
  line-height: 1.3;
  overflow-wrap: anywhere;
  white-space: normal;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
  color: var(--qc-text-high);
  font-family: var(--qc-font-mono);
  font-variant-numeric: tabular-nums;
  font-size: 1.125rem;
  line-height: 1.2;
  overflow-wrap: anywhere;
  white-space: normal;
  font-weight: 650;
}

[data-testid="stMetricDelta"] {
  color: var(--qc-primary);
  font-family: var(--qc-font-mono);
  font-variant-numeric: tabular-nums;
}

[data-testid="stDataFrame"],
[data-testid="stDataEditor"],
.stDataFrame,
.stDataEditor {
  width: 100%;
  max-width: 100%;
  overflow: hidden;
  background: var(--qc-surface-1);
  border: 1px solid var(--qc-border-subtle);
  border-radius: var(--qc-radius-md);
}

[data-testid="stDataFrame"] [role="grid"],
[data-testid="stDataEditor"] [role="grid"],
.stDataFrame [role="grid"],
.stDataEditor [role="grid"],
.glideDataEditor,
.gdg {
  background: var(--qc-surface-1);
  color: var(--qc-text-high);
  font-family: var(--qc-font-ui);
  font-size: 0.8125rem;
  font-variant-numeric: tabular-nums;
}

[data-testid="stDataFrame"] [role="columnheader"],
[data-testid="stDataEditor"] [role="columnheader"],
.stDataFrame [role="columnheader"],
.stDataEditor [role="columnheader"],
.glideDataEditor .gdg-header,
.gdg-header {
  background: var(--qc-surface-3);
  color: var(--qc-text-high);
  border-bottom: 1px solid var(--qc-border-strong);
  font-family: var(--qc-font-ui);
  font-weight: 650;
}

[data-testid="stDataFrame"] [role="row"],
[data-testid="stDataEditor"] [role="row"],
.stDataFrame [role="row"],
.stDataEditor [role="row"],
.glideDataEditor .gdg-cell,
.gdg-cell {
  border-color: var(--qc-border-subtle);
  color: var(--qc-text-high);
  font-family: var(--qc-font-ui);
}

[data-testid="stDataEditor"] [role="gridcell"],
.stDataEditor [role="gridcell"],
.glideDataEditor .gdg-cell,
.gdg-cell {
  min-height: 2.25rem;
}

[data-testid="stDataFrame"] [role="row"]:hover,
[data-testid="stDataEditor"] [role="row"]:hover,
.stDataFrame [role="row"]:hover,
.stDataEditor [role="row"]:hover {
  background: var(--qc-green-hover);
}

[data-testid="stPlotlyChart"] {
  padding: 0.75rem;
  background: var(--qc-surface-1);
  border: 1px solid var(--qc-border-subtle);
  border-radius: var(--qc-radius-md);
}

[data-testid="stAlert"] {
  background: var(--qc-surface-2);
  border: 1px solid var(--qc-border-strong);
  color: var(--qc-text-high);
}

.qc-health {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  align-items: baseline;
  gap: 0.25rem 0.75rem;
  margin: 0.75rem 0 1rem;
  padding: 0.75rem 0.875rem;
  background: var(--qc-surface-2);
  border: 1px solid var(--qc-border-subtle);
  border-left: 3px solid var(--qc-warning);
  border-radius: var(--qc-radius-sm);
}

.qc-health__label {
  color: var(--qc-text-medium);
  font-size: 0.6875rem;
  line-height: 1.3;
  font-weight: 700;
  text-transform: uppercase;
}

.qc-health strong {
  color: var(--qc-warning);
  font-family: var(--qc-font-mono);
  font-size: 1rem;
  font-variant-numeric: tabular-nums;
}

.qc-health p {
  grid-column: 1 / -1;
  margin: 0;
  color: var(--qc-text-medium);
  font-size: 0.8125rem;
  line-height: 1.4;
  overflow-wrap: anywhere;
}

.qc-health--ready {
  background: var(--qc-green-hover);
  border-color: var(--qc-green-border);
  border-left-color: var(--qc-primary);
}

.qc-health--ready .qc-health__label,
.qc-health--ready strong {
  color: var(--qc-primary);
}

.qc-health--under,
.qc-health--over {
  border-left-color: var(--qc-warning);
}

.qc-health--invalid,
.qc-health--empty {
  border-left-color: var(--qc-error);
}

.qc-health--invalid .qc-health__label,
.qc-health--invalid strong,
.qc-health--empty .qc-health__label,
.qc-health--empty strong {
  color: var(--qc-error);
}

.qc-empty-state {
  display: grid;
  align-content: center;
  min-height: 15rem;
  padding: 2rem 1.5rem;
  background: var(--qc-surface-1);
  border: 1px dashed var(--qc-border-strong);
  border-radius: var(--qc-radius-md);
  text-align: center;
}

.qc-empty-state > span {
  color: var(--qc-primary);
  font-family: var(--qc-font-mono);
  font-size: 0.6875rem;
  font-variant-numeric: tabular-nums;
  font-weight: 700;
  text-transform: uppercase;
}

.qc-empty-state h3 {
  margin: 0.5rem 0 0;
  padding: 0;
  border: 0;
  color: var(--qc-text-high);
  font-size: 1rem;
  line-height: 1.4;
}

.qc-empty-state p {
  max-width: 24rem;
  margin: 0.5rem auto 0;
  color: var(--qc-text-medium);
  font-size: 0.875rem;
  line-height: 1.5;
}

.stCaption,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
  color: var(--qc-text-disabled);
  font-family: var(--qc-font-ui);
}

a,
a:visited {
  color: var(--qc-secondary);
}

hr {
  border-color: var(--qc-border-subtle);
}

@media (max-width: 1440px) {
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(3)):has(> [data-testid="stColumn"] [data-testid="stNumberInput"]) {
    flex-wrap: wrap;
    gap: 0.75rem;
  }

  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(3)):has(> [data-testid="stColumn"] [data-testid="stNumberInput"])
    > [data-testid="stColumn"] {
    flex: 1 1 100%;
    width: 100%;
    min-width: 0;
  }
}

@media (min-width: 1441px) {
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stNumberInput"]),
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stSelectbox"]) {
    flex-wrap: wrap;
  }

  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stNumberInput"])
    > [data-testid="stColumn"],
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stSelectbox"])
    > [data-testid="stColumn"] {
    flex: 1 1 100%;
    width: 100%;
    min-width: 0;
  }
}

@media (max-width: 768px) {
  [data-testid="stMainBlockContainer"],
  .block-container {
    padding-left: 1rem;
    padding-right: 1rem;
    padding-top: 1.25rem;
  }

  .qc-hero {
    padding-top: 0.75rem;
    margin-bottom: 1rem;
  }

  .qc-hero h1 {
    font-size: 1.75rem;
  }

  .qc-stepper {
    grid-template-columns: minmax(0, 1fr);
    gap: 0.25rem;
    margin-bottom: 1rem;
    overflow: hidden;
  }

  .qc-step {
    min-height: 2.25rem;
    padding: 0.375rem 0.5rem;
  }

  [data-testid="stNumberInput"] input {
    font-size: 1rem;
  }

  [data-testid="stMetric"] {
    min-height: auto;
  }

  [data-testid="stDataFrame"],
  [data-testid="stDataEditor"],
  .stDataFrame,
  .stDataEditor {
    max-width: 100%;
    overflow: auto;
  }

  .qc-empty-state {
    min-height: 11rem;
    padding: 1.5rem 1rem;
  }
}

@media (max-width: 640px) {
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stNumberInput"]),
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stSelectbox"]) {
    flex-wrap: wrap;
  }

  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stNumberInput"])
    > [data-testid="stColumn"],
  [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(2)):not(
      :has(> [data-testid="stColumn"]:nth-child(3))
    ):has([data-testid="stSelectbox"])
    > [data-testid="stColumn"] {
    flex: 1 1 100%;
    width: 100%;
    min-width: 0;
  }
}
</style>
"""
