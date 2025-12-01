import reflex as rx
from app.state.analytics_state import AnalyticsState
from app.ui.layout import layout

def analytics_page() -> rx.Component:
    return layout(
        rx.vstack(
            rx.heading("📊 Deep Analytics", size="5"),
            rx.text(
                "Category breakdown (where the money actually goes).",
                color="gray",
                size="2",
            ),
            rx.divider(),
            
            # Category breakdown table
            rx.card(
                rx.heading("Spend by Category", size="4"),
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Category"),
                            rx.table.column_header_cell("Amount (€)"),
                            rx.table.column_header_cell("Share"),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            AnalyticsState.metrics.category_breakdown,
                            lambda row: rx.table.row(
                                rx.table.cell(row["category"]),
                                rx.table.cell(row["amount"]),
                                rx.table.cell(row["share"]),
                            ),
                        ),
                    ),
                ),
                width="100%",
                margin_top="1em",
            ),
            
            # Top merchants
            rx.card(
                rx.heading("Top Merchants", size="4"),
                rx.foreach(
                    AnalyticsState.metrics.top_merchants,
                    lambda m: rx.hstack(
                        rx.text(m["merchant"]),
                        rx.spacer(),
                        rx.text(m["amount"]),
                        width="100%"
                    )
                ),
                width="100%",
                margin_top="1em",
            ),
            
            width="100%",
            spacing="4",
            padding="2em",
            on_mount=AnalyticsState.load_metrics
        )
    )
