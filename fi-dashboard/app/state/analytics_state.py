import reflex as rx
from datetime import date, timedelta
from backend.domain.metrics_analytics import compute_analytics_metrics, AnalyticsMetrics

class AnalyticsState(rx.State):
    metrics: AnalyticsMetrics = AnalyticsMetrics(
        personal_inflation=0, impulse_spend_index=0, recurring_ratio=0,
        top_merchants=[], category_breakdown=[]
    )
    
    def load_metrics(self):
        start = date.today() - timedelta(days=365)
        end = date.today()
        self.metrics = compute_analytics_metrics(start, end)
