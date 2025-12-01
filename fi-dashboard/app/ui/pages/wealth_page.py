import reflex as rx
from app.state.wealth_state import WealthState
from app.ui.layout import layout

def wealth_page() -> rx.Component:
    return layout(
        rx.vstack(
            rx.heading("💰 Wealth Tracker", size="5"),
            rx.text("Asset allocation and currency exposure.", color="gray", size="2"),
            rx.divider(),
            
            # Asset allocation table
            rx.card(
                rx.heading("Asset Allocation", size="4"),
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Asset"),
                            rx.table.column_header_cell("Value (€)"),
                            rx.table.column_header_cell("Share"),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            WealthState.metrics.asset_allocation,
                            lambda row: rx.table.row(
                                rx.table.cell(row["asset"]),
                                rx.table.cell(row["value"]),
                                rx.table.cell(row["share"]),
                            ),
                        ),
                    ),
                ),
                width="100%",
                margin_top="1em",
            ),
            
            # Currency exposure table
            rx.card(
                rx.heading("Currency Exposure", size="4"),
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Currency"),
                            rx.table.column_header_cell("Value (€)"),
                            rx.table.column_header_cell("Share"),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            WealthState.metrics.currency_exposure,
                            lambda row: rx.table.row(
                                rx.table.cell(row["currency"]),
                                rx.table.cell(row["value"]),
                                rx.table.cell(row["share"]),
                            ),
                        ),
                    ),
                ),
                width="100%",
                margin_top="1em",
            ),
            
            width="100%",
            spacing="4",
            padding="2em",
            on_mount=WealthState.load_metrics
        )
    )
