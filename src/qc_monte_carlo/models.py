from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType


__all__ = [
    "ASSET_OPTIONS",
    "ASSET_UNIVERSE",
    "CASHFLOW_MODES",
    "DEFAULT_ALLOCATION_ROWS",
    "FREQUENCIES",
    "INFLATION_MODELS",
    "INTERVALS",
    "PORTFOLIO_TYPES",
    "REBALANCING",
    "SEQUENCE_RISK",
    "SIMULATION_MODELS",
    "TAX_TREATMENTS",
    "TIME_SERIES_MODELS",
    "YES_NO",
    "AssetClass",
    "PercentileBand",
    "SimulationConfig",
    "SimulationResult",
    "asset_by_id",
    "asset_options",
    "default_allocation_rows",
]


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
class PercentileBand:
    year: float
    p05: float
    p10: float
    p20: float
    p25: float
    p40: float
    p50: float
    p60: float
    p75: float
    p80: float
    p90: float
    p95: float

    def as_dict(self) -> dict[str, float]:
        return {
            "year": self.year,
            "p05": self.p05,
            "p10": self.p10,
            "p20": self.p20,
            "p25": self.p25,
            "p40": self.p40,
            "p50": self.p50,
            "p60": self.p60,
            "p75": self.p75,
            "p80": self.p80,
            "p90": self.p90,
            "p95": self.p95,
        }


def _percentile_band_from_mapping(row: Mapping[str, float]) -> PercentileBand:
    return PercentileBand(
        year=row["year"],
        p05=row["p05"],
        p10=row["p10"],
        p20=row["p20"],
        p25=row["p25"],
        p40=row["p40"],
        p50=row["p50"],
        p60=row["p60"],
        p75=row["p75"],
        p80=row["p80"],
        p90=row["p90"],
        p95=row["p95"],
    )


def _coerce_percentile_band(band: PercentileBand | Mapping[str, float]) -> PercentileBand:
    if isinstance(band, PercentileBand):
        return band
    return _percentile_band_from_mapping(band)


@dataclass(frozen=True)
class SimulationResult:
    config: SimulationConfig
    bands: tuple[PercentileBand, ...]
    terminal: tuple[float, ...]
    survival_rate: float
    median_terminal: float
    p10_terminal: float
    p90_terminal: float
    tail_value: float
    median_failure: float | None
    median_drawdown: float
    max_y: float

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "bands",
            tuple(_coerce_percentile_band(band) for band in self.bands),
        )
        object.__setattr__(self, "terminal", tuple(self.terminal))

    def band_rows(self) -> list[dict[str, float]]:
        return [band.as_dict() for band in self.bands]


ASSET_UNIVERSE: tuple[AssetClass, ...] = (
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
)

ASSET_OPTIONS: Mapping[str, str] = MappingProxyType(
    {asset.name: asset.id for asset in ASSET_UNIVERSE}
)

DEFAULT_ALLOCATION_ROWS: tuple[Mapping[str, float | str], ...] = tuple(
    MappingProxyType(row)
    for row in (
        {"asset_id": "us_stock", "weight_pct": 60.0},
        {"asset_id": "treasury_notes", "weight_pct": 40.0},
        {"asset_id": "", "weight_pct": 0.0},
        {"asset_id": "", "weight_pct": 0.0},
        {"asset_id": "", "weight_pct": 0.0},
    )
)

PORTFOLIO_TYPES: Mapping[str, str] = MappingProxyType(
    {
        "Asset Classes": "asset_classes",
        "Fund / ETF tickers (mock)": "fund_tickers",
        "Custom forecasts (mock)": "custom_forecasts",
    }
)

CASHFLOW_MODES: Mapping[str, str] = MappingProxyType(
    {
        "Withdraw fixed amount periodically": "withdraw",
        "Contribute fixed amount periodically": "contribute",
        "No external cashflows": "none",
    }
)

FREQUENCIES: Mapping[str, str] = MappingProxyType(
    {
        "Annually": "annually",
        "Quarterly": "quarterly",
        "Monthly": "monthly",
    }
)

TAX_TREATMENTS: Mapping[str, str] = MappingProxyType(
    {
        "Pre-tax Returns": "pretax",
        "After-tax return drag": "aftertax",
    }
)

SIMULATION_MODELS: Mapping[str, str] = MappingProxyType(
    {
        "Forecasted Returns": "forecasted",
        "Historical-like Returns": "historical",
        "Conservative Stress": "stress",
        "High Volatility": "highvol",
    }
)

TIME_SERIES_MODELS: Mapping[str, str] = MappingProxyType(
    {
        "Normal Returns": "normal",
        "Fat-tail Returns": "fat_tails",
        "Bootstrap-like Regime": "bootstrap",
    }
)

YES_NO: Mapping[str, bool] = MappingProxyType(
    {
        "Yes": True,
        "No": False,
    }
)

SEQUENCE_RISK: Mapping[str, str] = MappingProxyType(
    {
        "No Adjustments": "none",
        "Early bear market": "early_bear",
        "Late bear market": "late_bear",
        "Random shock years": "random_shock",
    }
)

INFLATION_MODELS: Mapping[str, str] = MappingProxyType(
    {
        "Historical Inflation": "historical",
        "Fixed Inflation Rate": "fixed",
        "No Inflation": "none",
    }
)

REBALANCING: Mapping[str, str] = MappingProxyType(
    {
        "Rebalance annually": "annual",
        "Rebalance quarterly": "quarterly",
        "Rebalance at 5% drift": "threshold",
        "Never rebalance": "never",
    }
)

INTERVALS: Mapping[str, str] = MappingProxyType(
    {
        "Defaults: P10-P90 / P25-P75": "defaults",
        "Wide: P5-P95 / P20-P80": "wide",
        "Narrow: P20-P80 / P40-P60": "narrow",
        "Tail focus: P5-P95 / P10-P90": "tail",
    }
)


def asset_by_id(asset_id: str) -> AssetClass:
    for asset in ASSET_UNIVERSE:
        if asset.id == asset_id:
            return asset
    raise KeyError(f"Unknown asset id: {asset_id}")


def asset_options() -> dict[str, str]:
    return dict(ASSET_OPTIONS)


def default_allocation_rows() -> list[dict[str, float | str]]:
    return [dict(row) for row in DEFAULT_ALLOCATION_ROWS]
