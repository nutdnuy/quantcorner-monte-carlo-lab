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
  background:
    radial-gradient(circle at top left, rgba(6, 10, 9, 0.55), transparent 36rem),
    var(--qc-bg);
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
  padding-top: 2rem;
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
  font-size: clamp(2rem, 4vw, 3.25rem);
  line-height: 1.08;
  font-weight: 700;
}

.qc-hero p {
  max-width: 46rem;
  margin: 0.75rem 0 0;
  color: var(--qc-text-medium);
  font-size: 1rem;
  line-height: 1.55;
}

[data-testid="column"] > div,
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
    color 120ms ease;
}

[data-testid="stBaseButton-primary"],
[data-testid="baseButton-primary"] {
  background: var(--qc-primary);
  border: 1px solid var(--qc-primary);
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

[data-testid="stMetric"] {
  min-height: 7rem;
  padding: 1rem;
  background: var(--qc-surface-1);
  border: 1px solid var(--qc-border-subtle);
  border-radius: var(--qc-radius-md);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
  color: var(--qc-text-medium);
  font-family: var(--qc-font-ui);
  font-size: 0.8125rem;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
  color: var(--qc-text-high);
  font-family: var(--qc-font-mono);
  font-variant-numeric: tabular-nums;
  font-size: clamp(1.55rem, 2.2vw, 2.4rem);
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

  [data-testid="stMetric"] {
    min-height: auto;
  }
}
</style>
"""
