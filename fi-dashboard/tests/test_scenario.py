import pytest
from backend.scenario.deterministic import run_deterministic_projection, ScenarioParams

def test_deterministic_projection():
    params = ScenarioParams(
        initial_net_worth=10000,
        monthly_savings=1000,
        annual_return_rate=0.0, # No growth
        inflation_rate=0.0,
        years=1,
        withdrawal_rate=0.04
    )
    
    results = run_deterministic_projection(params)
    
    # After 1 year (12 months), should have saved 12 * 1000 = 12000
    # Total = 10000 + 12000 = 22000
    
    last_res = results[-1] # Year 1
    assert last_res.year == 1
    assert last_res.net_worth_nominal == pytest.approx(22000.0)
