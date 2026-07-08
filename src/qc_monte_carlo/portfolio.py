from __future__ import annotations

from typing import Union

from qc_monte_carlo.models import SimulationConfig, asset_by_id


AllocationRow = dict[str, Union[float, str]]


def active_allocations(rows: list[AllocationRow]) -> list[AllocationRow]:
    active: list[AllocationRow] = []
    for row in rows:
        asset_id = str(row.get("asset_id", ""))
        weight = float(row.get("weight_pct", 0.0) or 0.0)
        if asset_id and weight > 0:
            active.append({"asset_id": asset_id, "weight_pct": weight})
    return active


def normalize_allocations(rows: list[AllocationRow]) -> list[AllocationRow]:
    active_row_indexes = [
        index
        for index, row in enumerate(rows)
        if str(row.get("asset_id", "")) and float(row.get("weight_pct", 0.0) or 0.0) > 0
    ]
    total = sum(float(rows[index].get("weight_pct", 0.0) or 0.0) for index in active_row_indexes)
    if total <= 0:
        return [dict(row) for row in rows]

    last_active_index = active_row_indexes[-1]
    running_total = 0.0
    normalized: list[AllocationRow] = []

    for index, row in enumerate(rows):
        asset_id = str(row.get("asset_id", ""))
        weight = float(row.get("weight_pct", 0.0) or 0.0)
        if not asset_id or weight <= 0:
            normalized.append({"asset_id": asset_id, "weight_pct": 0.0})
            continue
        if index == last_active_index:
            next_weight = round(max(0.0, 100.0 - running_total), 1)
        else:
            next_weight = round((weight / total) * 100.0, 1)
            running_total += next_weight
        normalized.append({"asset_id": asset_id, "weight_pct": next_weight})
    return normalized


def annual_cashflow(config: SimulationConfig) -> float:
    multipliers = {"annually": 1, "quarterly": 4, "monthly": 12}
    if config.cashflow_frequency not in multipliers:
        raise ValueError(f"Unsupported cashflow frequency: {config.cashflow_frequency}.")
    if config.cashflow_mode not in {"withdraw", "contribute", "none"}:
        raise ValueError(f"Unsupported cashflow mode: {config.cashflow_mode}.")
    if config.cashflow_mode == "none":
        return 0.0
    multiplier = multipliers[config.cashflow_frequency]
    amount = config.cashflow_amount * multiplier
    return -amount if config.cashflow_mode == "contribute" else amount


def interval_profile(value: str) -> dict[str, str]:
    if value == "wide":
        return {
            "outer_low": "p05",
            "outer_high": "p95",
            "inner_low": "p20",
            "inner_high": "p80",
            "outer_label": "P5-P95",
            "inner_label": "P20-P80",
        }
    if value == "narrow":
        return {
            "outer_low": "p20",
            "outer_high": "p80",
            "inner_low": "p40",
            "inner_high": "p60",
            "outer_label": "P20-P80",
            "inner_label": "P40-P60",
        }
    if value == "tail":
        return {
            "outer_low": "p05",
            "outer_high": "p95",
            "inner_low": "p10",
            "inner_high": "p90",
            "outer_label": "P5-P95",
            "inner_label": "P10-P90",
        }
    return {
        "outer_low": "p10",
        "outer_high": "p90",
        "inner_low": "p25",
        "inner_high": "p75",
        "outer_label": "P10-P90",
        "inner_label": "P25-P75",
    }


def validate_inputs(config: SimulationConfig, rows: list[AllocationRow]) -> list[str]:
    errors: list[str] = []
    if config.initial_amount <= 0:
        errors.append("Initial amount must be greater than 0.")
    if config.cashflow_amount < 0:
        errors.append("Cashflow amount must not be negative.")
    if config.years < 1 or config.years > 60:
        errors.append("Years must be between 1 and 60.")
    if config.risk_free_rate < -0.05 or config.risk_free_rate > 0.20:
        errors.append("Risk-free rate must be between -5% and 20%.")
    if config.fixed_inflation_rate < -0.05 or config.fixed_inflation_rate > 0.20:
        errors.append("Fixed inflation rate must be between -5% and 20%.")
    if config.cashflow_mode == "withdraw" and annual_cashflow(config) > config.initial_amount * 0.20:
        errors.append("Withdrawal amount is above 20% of initial amount.")

    active = active_allocations(rows)
    total = round(sum(float(row.get("weight_pct", 0.0) or 0.0) for row in rows), 1)
    if not active:
        errors.append("Choose at least one positive-weight asset class.")

    seen: set[str] = set()
    for row in rows:
        asset_id = str(row.get("asset_id", ""))
        weight = float(row.get("weight_pct", 0.0) or 0.0)
        if not asset_id and weight > 0:
            errors.append("Choose an asset class for every positive-weight row.")
        if asset_id and weight > 0:
            try:
                asset = asset_by_id(asset_id)
            except KeyError:
                errors.append(f"Unknown asset class: {asset_id}.")
                continue
            if asset_id in seen:
                errors.append(f"Duplicate asset class: {asset.name}.")
            seen.add(asset_id)

    if abs(total - 100.0) > 0.05:
        errors.append(f"Asset allocation must total 100.0%; current total is {total:.1f}%.")
    return errors
