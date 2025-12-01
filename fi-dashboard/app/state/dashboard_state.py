from datetime import date, timedelta
import reflex as rx
from backend.domain.metrics_executive import compute_executive_metrics, ExecutiveMetrics

class DashboardState(rx.State):
    """State for the executive dashboard."""
    
    metrics: ExecutiveMetrics = ExecutiveMetrics(
        net_worth=0, liquidity_ratio=0, savings_rate=0, runway_months=0,
        fi_ratio=0, effective_tax_rate=0, fee_drag=0, credit_utilization=0,
        liquidity_percentage=0, fi_percentage=0, tax_percentage=0,
        savings_percentage=0, credit_percentage=0,
        net_worth_series=[], cashflow_series=[]
    )
    
    start_date: str = (date.today() - timedelta(days=365)).isoformat()
    end_date: str = date.today().isoformat()
    
    def load_metrics(self):
        """Load metrics from the backend."""
        print("Loading metrics...")
        try:
            s = date.fromisoformat(self.start_date)
            e = date.fromisoformat(self.end_date)
            self.metrics = compute_executive_metrics(s, e)
        except Exception as e:
            print(f"Error loading metrics: {e}")
            # Keep default or set error state


