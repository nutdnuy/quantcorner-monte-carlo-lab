from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from typing import Optional, Union

import numpy as np

from qc_monte_carlo.models import (
    AssetClass,
    PercentileBand,
    SimulationConfig,
    SimulationResult,
    asset_by_id,
)
from qc_monte_carlo.portfolio import active_allocations, annual_cashflow


AllocationValue = Union[float, str]
AllocationRow = Mapping[str, AllocationValue]

__all__ = ["corr_for", "run_simulation"]


def _assumptions(model: str) -> dict[str, float]:
    if model == "stress":
        return {"mu_shift": -0.012, "vol_scale": 1.12, "shock_scale": 1.08, "inflation": 0.030}
    if model == "highvol":
        return {"mu_shift": 0.004, "vol_scale": 1.28, "shock_scale": 1.28, "inflation": 0.027}
    if model == "historical":
        return {"mu_shift": -0.003, "vol_scale": 1.05, "shock_scale": 1.04, "inflation": 0.026}
    return {"mu_shift": 0.0, "vol_scale": 1.0, "shock_scale": 1.0, "inflation": 0.025}


def _adjusted_asset(asset: AssetClass, profile: Mapping[str, float], config: SimulationConfig) -> AssetClass:
    mu_weight = 0.5 if asset.group == "bond" else 0.15 if asset.group == "cash" else 1.0
    vol_weight = 1.0 if asset.group == "cash" else profile["vol_scale"]
    base_return = config.risk_free_rate if asset.group == "cash" else asset.mu
    return AssetClass(
        id=asset.id,
        name=asset.name,
        color=asset.color,
        group=asset.group,
        mu=max(-0.03, base_return + profile["mu_shift"] * mu_weight),
        vol=asset.vol * vol_weight,
    )


def corr_for(asset_a_id: str, asset_b_id: str, use_historical_correlations: bool) -> float:
    asset_a = asset_by_id(asset_a_id)
    asset_b = asset_by_id(asset_b_id)
    if asset_a.id == asset_b.id:
        return 1.0
    if not use_historical_correlations:
        if asset_a.group == "cash" or asset_b.group == "cash":
            return 0.02
        if asset_a.group == asset_b.group:
            return 0.36
        return 0.12
    if asset_a.group == "cash" or asset_b.group == "cash":
        return 0.04
    if asset_a.group == "equity" and asset_b.group == "equity":
        return 0.78
    if asset_a.group == "bond" and asset_b.group == "bond":
        return 0.66
    if {asset_a.group, asset_b.group} == {"equity", "bond"}:
        return -0.05
    if asset_a.group == "real_asset" and asset_b.group == "real_asset":
        return 0.38
    if {asset_a.group, asset_b.group} == {"real_asset", "bond"}:
        return 0.08
    return 0.28


def _inflation_rate(config: SimulationConfig, profile: Mapping[str, float]) -> float:
    if not config.inflation_adjusted or config.inflation_model == "none":
        return 0.0
    if config.inflation_model == "fixed":
        return config.fixed_inflation_rate
    return profile["inflation"]


def _time_series_shock(rng: np.random.Generator, model: str) -> float:
    z = float(rng.normal())
    if model == "fat_tails" and float(rng.random()) < 0.08:
        z *= 2.2
    if model == "bootstrap":
        sample = np.array([-1.85, -1.15, -0.65, -0.20, 0.10, 0.42, 0.80, 1.22, 1.68])
        z = float(rng.choice(sample) + rng.normal() * 0.22)
    return z


def _sequence_shock(
    config: SimulationConfig,
    year: int,
    rng: np.random.Generator,
    risk_weight: float,
    profile: Mapping[str, float],
) -> float:
    if config.sequence_risk == "none":
        return 0.0
    in_window = (
        config.sequence_risk == "early_bear"
        and year <= 4
        or config.sequence_risk == "late_bear"
        and year > config.years - 4
        or config.sequence_risk == "random_shock"
    )
    if not in_window:
        return 0.0
    probability = 0.07 if config.sequence_risk == "random_shock" else 0.16
    if float(rng.random()) >= probability:
        return 0.0
    return -(0.08 + float(rng.random()) * 0.16) * max(0.25, risk_weight) * profile["shock_scale"]


def _percentile(values: Sequence[float], p: float) -> float:
    return float(np.percentile(np.array(values, dtype=float), p * 100.0))


def _seed_for(config: SimulationConfig, portfolio_assets: Sequence[tuple[AssetClass, float]]) -> int:
    if config.seed is not None:
        return config.seed
    allocation_seed = sum(
        (index + 1) * round(weight * 1000) * len(asset.id)
        for index, (asset, weight) in enumerate(portfolio_assets)
    )
    return round(
        config.initial_amount
        + config.cashflow_amount
        + config.years * 97
        + config.risk_free_rate * 10_000
        + config.fixed_inflation_rate * 10_000
        + len(config.cashflow_frequency) * 31
        + len(config.sequence_risk) * 17
        + len(config.time_series_model) * 13
        + allocation_seed
    )


def _band_for_year(year: int, values: Sequence[float]) -> PercentileBand:
    return PercentileBand(
        year=float(year),
        p05=_percentile(values, 0.05),
        p10=_percentile(values, 0.10),
        p20=_percentile(values, 0.20),
        p25=_percentile(values, 0.25),
        p40=_percentile(values, 0.40),
        p50=_percentile(values, 0.50),
        p60=_percentile(values, 0.60),
        p75=_percentile(values, 0.75),
        p80=_percentile(values, 0.80),
        p90=_percentile(values, 0.90),
        p95=_percentile(values, 0.95),
    )


def run_simulation(config: SimulationConfig, allocation_rows: Sequence[AllocationRow]) -> SimulationResult:
    profile = _assumptions(config.simulation_model).copy()
    if not config.use_historical_volatility:
        profile["vol_scale"] *= 0.85
        profile["shock_scale"] *= 0.90

    allocations = active_allocations([dict(row) for row in allocation_rows])
    portfolio_assets: list[tuple[AssetClass, float]] = []
    for row in allocations:
        asset = _adjusted_asset(asset_by_id(str(row["asset_id"])), profile, config)
        portfolio_assets.append((asset, float(row["weight_pct"]) / 100.0))

    mu = sum(asset.mu * weight for asset, weight in portfolio_assets)
    variance = 0.0
    for asset_i, weight_i in portfolio_assets:
        for asset_j, weight_j in portfolio_assets:
            variance += (
                weight_i
                * weight_j
                * corr_for(asset_i.id, asset_j.id, config.use_historical_correlations)
                * asset_i.vol
                * asset_j.vol
            )
    vol = math.sqrt(max(0.0001, variance))

    if config.tax_treatment == "aftertax":
        mu -= 0.005
    if config.portfolio_type == "fund_tickers":
        mu -= 0.001
    if config.rebalancing == "quarterly":
        mu -= 0.0005
        vol *= 0.98
    if config.rebalancing == "threshold":
        mu -= 0.001
        vol *= 1.03
    if config.rebalancing == "never":
        mu -= 0.002
        vol *= 1.08

    risk_weight = sum(
        weight for asset, weight in portfolio_assets if asset.group in {"equity", "real_asset"}
    )
    rng = np.random.default_rng(_seed_for(config, portfolio_assets))

    paths: list[list[float]] = []
    failures: list[float] = []
    drawdowns: list[float] = []
    terminal: list[float] = []
    survival_count = 0
    cashflow_inflation = _inflation_rate(config, profile)

    for _ in range(config.paths):
        value = float(config.initial_amount)
        cash = annual_cashflow(config)
        peak = value
        max_drawdown = 0.0
        failed_at: Optional[float] = None
        series = [value]

        for year in range(1, config.years + 1):
            z = _time_series_shock(rng, config.time_series_model)
            shock = _sequence_shock(config, year, rng, risk_weight, profile)
            annual_return = max(-0.72, min(0.66, mu + vol * z + shock))
            value = max(0.0, value * (1.0 + annual_return) - cash)
            if cashflow_inflation != 0:
                cash *= 1.0 + cashflow_inflation
            peak = max(peak, value)
            if peak > 0:
                max_drawdown = min(max_drawdown, value / peak - 1.0)
            if value <= 0 and failed_at is None:
                failed_at = float(year)
            series.append(value)

        if failed_at is None:
            survival_count += 1
        else:
            failures.append(failed_at)
        drawdowns.append(max_drawdown)
        terminal.append(series[-1])
        paths.append(series)

    bands = tuple(
        _band_for_year(year, [path[year] for path in paths])
        for year in range(config.years + 1)
    )
    max_y = max(config.initial_amount, _percentile(terminal, 0.95), max(band.p95 for band in bands))
    return SimulationResult(
        config=config,
        bands=bands,
        terminal=tuple(terminal),
        survival_rate=survival_count / config.paths,
        median_terminal=_percentile(terminal, 0.50),
        p10_terminal=_percentile(terminal, 0.10),
        p90_terminal=_percentile(terminal, 0.90),
        tail_value=_percentile(terminal, 0.05),
        median_failure=_percentile(failures, 0.50) if failures else None,
        median_drawdown=_percentile(drawdowns, 0.50),
        max_y=max_y,
    )
