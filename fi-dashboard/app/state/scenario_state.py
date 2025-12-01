import reflex as rx
from backend.scenario.deterministic import run_deterministic_projection, ScenarioParams, ProjectionResult

class ScenarioState(rx.State):
    # Inputs
    initial_net_worth: float = 10000.0
    monthly_savings: float = 500.0
    annual_return_rate: float = 7.0  # Percent
    inflation_rate: float = 2.0  # Percent
    years: int = 20
    withdrawal_rate: float = 4.0  # Percent
    
    # Results
    results: list[dict] = []
    
    def set_initial_net_worth(self, value: str):
        """on_change handler - value is always a string."""
        try:
            self.initial_net_worth = float(value) if value else 10000.0
        except ValueError:
            self.initial_net_worth = 10000.0

    def set_monthly_savings(self, value: str):
        try:
            self.monthly_savings = float(value) if value else 500.0
        except ValueError:
            self.monthly_savings = 500.0

    def set_annual_return_rate(self, value: str):
        try:
            self.annual_return_rate = float(value) if value else 7.0
        except ValueError:
            self.annual_return_rate = 7.0

    def set_inflation_rate(self, value: str):
        try:
            self.inflation_rate = float(value) if value else 2.0
        except ValueError:
            self.inflation_rate = 2.0

    def set_years(self, value: str):
        try:
            self.years = int(float(value)) if value else 20
        except ValueError:
            self.years = 20

    def set_withdrawal_rate(self, value: str):
        try:
            self.withdrawal_rate = float(value) if value else 4.0
        except ValueError:
            self.withdrawal_rate = 4.0
    
    def run_simulation(self):
        params = ScenarioParams(
            initial_net_worth=self.initial_net_worth,
            monthly_savings=self.monthly_savings,
            annual_return_rate=self.annual_return_rate / 100.0,
            inflation_rate=self.inflation_rate / 100.0,
            years=self.years,
            withdrawal_rate=self.withdrawal_rate / 100.0
        )
        
        sim_results = run_deterministic_projection(params)
        
        self.results = [
            {
                "year": r.year,
                "net_worth_nominal": r.net_worth_nominal,
                "net_worth_real": r.net_worth_real,
                "passive_income": r.passive_income_annual
            }
            for r in sim_results
        ]
