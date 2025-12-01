"""Deterministic investment projection model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass
class ScenarioParams:
    """Input parameters for a deterministic projection."""

    initial_net_worth: float
    monthly_savings: float
    annual_return_rate: float  # e.g., 0.07 for 7%
    inflation_rate: float  # e.g., 0.02 for 2%
    years: int
    withdrawal_rate: float  # e.g., 0.04 for 4%


@dataclass
class ProjectionResult:
    """Output for a single year of the projection."""

    year: int
    net_worth_nominal: float
    net_worth_real: float
    passive_income_annual: float


def run_deterministic_projection(params: ScenarioParams) -> List[ProjectionResult]:
    """Run a simple compounding projection based on monthly contributions.

    Returns a list of annual snapshots to support charting and tabular displays.
    """

    monthly_return = params.annual_return_rate / 12.0
    monthly_inflation = params.inflation_rate / 12.0

    net_worth = params.initial_net_worth
    inflation_factor = 1.0
    results: list[ProjectionResult] = []

    for month in range(1, params.years * 12 + 1):
        # Apply growth and contribution
        net_worth = net_worth * (1 + monthly_return) + params.monthly_savings

        # Track inflation effect for real purchasing power
        inflation_factor *= 1 + monthly_inflation

        if month % 12 == 0:
            year = month // 12
            net_worth_real = net_worth / inflation_factor if inflation_factor else net_worth
            passive_income = net_worth * params.withdrawal_rate

            results.append(
                ProjectionResult(
                    year=year,
                    net_worth_nominal=net_worth,
                    net_worth_real=net_worth_real,
                    passive_income_annual=passive_income,
                )
            )

    return results
