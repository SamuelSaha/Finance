import reflex as rx
from app.state.dashboard_state import DashboardState
from app.ui.layout import layout
from app.ui.components.cards import metric_card
from app.ui.components.charts import net_worth_chart, cashflow_chart
from app.ui.components.gauges import circular_progress, progress_bar
from app.ui.components.alerts import alert_row

def executive_page() -> rx.Component:
    return layout(
        rx.vstack(
            rx.heading("Executive Dashboard", size="6"),
            rx.text("Financial Overview", color="gray"),
            
            rx.divider(),
            
            # Top Metrics Row
            rx.grid(
                metric_card("Net Worth", f"€{DashboardState.metrics.net_worth:,.2f}", "Total Assets - Liabilities", "dollar-sign", "green"),
                metric_card("Savings Rate", f"{DashboardState.metrics.savings_rate*100:.1f}%", "Target: 50%", "percent", "blue"),
                metric_card("Runway", f"{DashboardState.metrics.runway_months:.1f} mo", "Liquid / Monthly Exp", "activity", "purple"),
                metric_card("FI Progress", f"{DashboardState.metrics.fi_ratio*100:.1f}%", "Passive / Expenses", "flag", "orange"),
                columns="4",
                spacing="4",
                width="100%",
            ),
            
            # Charts Row
            rx.grid(
                rx.card(
                    net_worth_chart(DashboardState.metrics.net_worth_series),
                    width="100%",
                ),
                rx.card(
                    cashflow_chart(DashboardState.metrics.cashflow_series),
                    width="100%",
                ),
                columns="2",
                spacing="4",
                width="100%",
            ),
            
            # Bottom Row: Gauges & Alerts
            rx.grid(
                rx.card(
                    rx.vstack(
                        rx.heading("Key Ratios", size="4"),
                        rx.hstack(
                            circular_progress(DashboardState.metrics.liquidity_percentage, "Liquidity (Year)", "cyan"),
                            circular_progress(DashboardState.metrics.tax_percentage, "Eff. Tax Rate", "red"),
                            spacing="6",
                        ),
                        progress_bar(DashboardState.metrics.credit_percentage, "Credit Utilization", "yellow"),
                        width="100%",
                    )
                ),
                rx.card(
                    rx.vstack(
                        rx.heading("Alerts & Insights", size="4"),
                        alert_row("High spending detected in 'Restaurants' this month.", "warning"),
                        alert_row("Subscription 'Netflix' price increased.", "info"),
                        width="100%",
                    )
                ),
                columns="2",
                spacing="4",
                width="100%",
            ),
            
            spacing="6",
            padding="2em",
            width="100%",
            on_mount=DashboardState.load_metrics,
        )
    )
