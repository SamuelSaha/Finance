import reflex as rx
from backend.domain.metrics_wealth import compute_wealth_metrics, WealthMetrics

class WealthState(rx.State):
    metrics: WealthMetrics = WealthMetrics(
        asset_allocation=[], currency_exposure=[], real_roi=0, cash_buffer_months=0
    )
    
    def load_metrics(self):
        self.metrics = compute_wealth_metrics()
