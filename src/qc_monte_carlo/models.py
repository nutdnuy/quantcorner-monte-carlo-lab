from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AssetClass:
    id: str
    name: str
    color: str
    group: str
    mu: float
    vol: float


@dataclass(frozen=True)
class SimulationConfig:
    initial_amount: float = 1_000_000.0
    cashflow_amount: float = 45_000.0
    years: int = 30
    portfolio_type: str = "asset_classes"
    cashflow_mode: str = "withdraw"
    inflation_adjusted: bool = True
    cashflow_frequency: str = "annually"
    tax_treatment: str = "pretax"
    simulation_model: str = "forecasted"
    time_series_model: str = "normal"
    risk_free_rate: float = 0.037
    use_historical_volatility: bool = True
    use_historical_correlations: bool = True
    sequence_risk: str = "none"
    inflation_model: str = "historical"
    fixed_inflation_rate: float = 0.025
    rebalancing: str = "annual"
    intervals: str = "defaults"
    paths: int = 2_500
    seed: int | None = None


@dataclass(frozen=True)
class SimulationResult:
    config: SimulationConfig
    bands: list[dict[str, float]]
    terminal: list[float]
    survival_rate: float
    median_terminal: float
    p10_terminal: float
    p90_terminal: float
    tail_value: float
    median_failure: float | None
    median_drawdown: float
    max_y: float


ASSET_UNIVERSE: list[AssetClass] = [
    AssetClass("us_stock", "Total Stock Market (US)", "#69f0ae", "equity", 0.074, 0.165),
    AssetClass("intl_stock", "International Stocks", "#03dac6", "equity", 0.064, 0.180),
    AssetClass("em_stock", "Emerging Markets", "#81d4fa", "equity", 0.071, 0.235),
    AssetClass("treasury_notes", "Treasury Notes (10Y)", "#48d9e8", "bond", 0.036, 0.065),
    AssetClass("tips", "TIPS", "#b2dfdb", "bond", 0.028, 0.058),
    AssetClass("corp_bonds", "Investment Grade Bonds", "#b0bec5", "bond", 0.043, 0.085),
    AssetClass("reit", "REITs", "#ffb74d", "real_asset", 0.066, 0.205),
    AssetClass("gold", "Gold", "#ffd166", "real_asset", 0.035, 0.180),
    AssetClass("commodities", "Commodities", "#ff8a65", "real_asset", 0.038, 0.210),
    AssetClass("cash", "Cash / T-Bills", "#cfd8dc", "cash", 0.024, 0.012),
]

DEFAULT_ALLOCATION_ROWS: list[dict[str, float | str]] = [
    {"asset_id": "us_stock", "weight_pct": 60.0},
    {"asset_id": "treasury_notes", "weight_pct": 40.0},
    {"asset_id": "", "weight_pct": 0.0},
    {"asset_id": "", "weight_pct": 0.0},
    {"asset_id": "", "weight_pct": 0.0},
]

PORTFOLIO_TYPES = {
    "Asset Classes": "asset_classes",
    "Fund / ETF tickers (mock)": "fund_tickers",
    "Custom forecasts (mock)": "custom_forecasts",
}

CASHFLOW_MODES = {
    "Withdraw fixed amount periodically": "withdraw",
    "Contribute fixed amount periodically": "contribute",
    "No external cashflows": "none",
}

FREQUENCIES = {
    "Annually": "annually",
    "Quarterly": "quarterly",
    "Monthly": "monthly",
}

TAX_TREATMENTS = {
    "Pre-tax Returns": "pretax",
    "After-tax return drag": "aftertax",
}

SIMULATION_MODELS = {
    "Forecasted Returns": "forecasted",
    "Historical-like Returns": "historical",
    "Conservative Stress": "stress",
    "High Volatility": "highvol",
}

TIME_SERIES_MODELS = {
    "Normal Returns": "normal",
    "Fat-tail Returns": "fat_tails",
    "Bootstrap-like Regime": "bootstrap",
}

YES_NO = {
    "Yes": True,
    "No": False,
}

SEQUENCE_RISK = {
    "No Adjustments": "none",
    "Early bear market": "early_bear",
    "Late bear market": "late_bear",
    "Random shock years": "random_shock",
}

INFLATION_MODELS = {
    "Historical Inflation": "historical",
    "Fixed Inflation Rate": "fixed",
    "No Inflation": "none",
}

REBALANCING = {
    "Rebalance annually": "annual",
    "Rebalance quarterly": "quarterly",
    "Rebalance at 5% drift": "threshold",
    "Never rebalance": "never",
}

INTERVALS = {
    "Defaults: P10-P90 / P25-P75": "defaults",
    "Wide: P5-P95 / P20-P80": "wide",
    "Narrow: P20-P80 / P40-P60": "narrow",
    "Tail focus: P5-P95 / P10-P90": "tail",
}


def asset_by_id(asset_id: str) -> AssetClass:
    for asset in ASSET_UNIVERSE:
        if asset.id == asset_id:
            return asset
    raise KeyError(f"Unknown asset id: {asset_id}")


def asset_options() -> dict[str, str]:
    return {asset.name: asset.id for asset in ASSET_UNIVERSE}
