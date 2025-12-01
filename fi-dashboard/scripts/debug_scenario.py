import sys
import os
sys.path.append(os.getcwd())

from backend.scenario.deterministic import run_deterministic_projection, ScenarioParams

def debug():
    params = ScenarioParams(
        initial_net_worth=10000,
        monthly_savings=1000,
        annual_return_rate=0.0, # No growth
        inflation_rate=0.0,
        years=1,
        withdrawal_rate=0.04
    )
    
    results = run_deterministic_projection(params)
    last_res = results[-1]
    print(f"Year: {last_res.year}")
    print(f"NW Nominal: {last_res.net_worth_nominal}")

if __name__ == "__main__":
    debug()
