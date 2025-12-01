from dataclasses import dataclass
from typing import List, Dict

@dataclass
class ScenarioParams:
    initial_net_worth: float
    monthly_savings: float
    annual_return_rate: float # 0.07 for 7%
    inflation_rate: float # 0.02 for 2%
    years: int
    withdrawal_rate: float # 0.04 for 4% rule

@dataclass
class ProjectionResult:
    year: int
    net_worth_nominal: float
    net_worth_real: float
    passive_income_annual: float

def run_deterministic_projection(params: ScenarioParams) -> List[ProjectionResult]:
    results = []
    
    nw_nominal = params.initial_net_worth
    nw_real = params.initial_net_worth
    
    monthly_return = (1 + params.annual_return_rate)**(1/12) - 1
    monthly_inflation = (1 + params.inflation_rate)**(1/12) - 1
    
    for y in range(params.years + 1):
        # Snapshot at start of year
        passive_income = nw_nominal * params.withdrawal_rate
        
        results.append(ProjectionResult(
            year=y,
            net_worth_nominal=nw_nominal,
            net_worth_real=nw_real,
            passive_income_annual=passive_income
        ))
        
        if y == params.years:
            break
            
        # Simulate 12 months
        for m in range(12):
            # Growth
            nw_nominal = nw_nominal * (1 + monthly_return)
            nw_nominal += params.monthly_savings
            
            # Real value adjustment (discounting nominal by inflation)
            # Or simpler: grow real by (return - inflation) approx
            # Let's do precise discounting for real value
            # Actually, simpler model: Real Return = (1+r)/(1+i) - 1
            
            # Let's just update real NW separately
            real_monthly_return = (1 + params.annual_return_rate) / (1 + params.inflation_rate) - 1
            # Convert annual real return to monthly
            real_monthly_factor = (1 + real_monthly_return)**(1/12)
            
            nw_real = nw_real * real_monthly_factor + params.monthly_savings # Assuming savings are inflation-adjusted (purchasing power constant)
            
    return results
