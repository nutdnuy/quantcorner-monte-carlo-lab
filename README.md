# QuantCorner Streamlit Monte Carlo Lab

Streamlit implementation of the QuantCorner Monte Carlo Lab prototype.

## Run

```bash
cd /Users/nuthdanai/Documents/Codex/2026-07-08/new-chat/outputs/streamlit-quantcorner-monte-carlo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py --server.port 8503
```

Open:

```text
http://localhost:8503
```

## Test

```bash
cd /Users/nuthdanai/Documents/Codex/2026-07-08/new-chat/outputs/streamlit-quantcorner-monte-carlo
source .venv/bin/activate
pytest -q
```

## Included Features

- Three-stage guided workspace: Plan inputs, Asset allocation, and Simulation results.
- Progressive disclosure keeps advanced model assumptions and detailed risk outputs collapsed until they are needed.
- Allocation health shows whether the portfolio is ready to run or needs a correction before simulation.
- The three workspace stages stack at 1100px and below; compact mobile controls and step rail apply at 768px and below while preserving the same 1-2-3 workflow.
- Starts with 5 allocation rows: 60% Total Stock Market (US), 40% Treasury Notes (10Y), and three empty rows.
- Supports additional allocation rows through the Streamlit data editor plus ADD ASSET.
- NORMALIZE rescales active rows to 100%.
- Advanced configuration includes cashflow mode, inflation adjustment, frequency, tax, simulation model, time-series model, risk-free rate, historical volatility, historical correlations, sequence risk, inflation model, fixed inflation, rebalancing, intervals, simulation paths, and random seed.
- Fan chart, terminal distribution, survival rate, tail value, drawdown, median failure year, and inspection checklist.
- QuantCorner / QuantSeras dark-green styling for dashboards and portfolio research tools.

## Model Scope

This is a UX prototype with mock return, volatility, correlation, inflation, tax, and rebalancing assumptions. It is not investment advice and must not be presented as a forecast engine.
