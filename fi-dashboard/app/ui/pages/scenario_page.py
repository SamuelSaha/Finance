import reflex as rx
from app.state.scenario_state import ScenarioState
from app.ui.layout import layout

def scenario_page() -> rx.Component:
    return layout(
        rx.vstack(
            rx.heading("🔮 Scenario Builder", size="5"),
            rx.text("Project your financial future", color="gray", size="2"),
            rx.divider(),
            
            # Input form
            rx.card(
                rx.heading("Scenario Parameters", size="4"),
                rx.vstack(
                    rx.hstack(
                        rx.vstack(
                            rx.text("Initial Net Worth (€)"),
                            rx.input(
                                value=ScenarioState.initial_net_worth,
                                on_change=ScenarioState.set_initial_net_worth,
                                type="number"
                            ),
                        ),
                        rx.vstack(
                            rx.text("Monthly Savings (€)"),
                            rx.input(
                                value=ScenarioState.monthly_savings,
                                on_change=ScenarioState.set_monthly_savings,
                                type="number"
                            ),
                        ),
                        width="100%",
                    ),
                    rx.hstack(
                        rx.vstack(
                            rx.text("Annual Return (%)"),
                            rx.input(
                                value=ScenarioState.annual_return_rate,
                                on_change=ScenarioState.set_annual_return_rate,
                                type="number"
                            ),
                        ),
                        rx.vstack(
                            rx.text("Inflation Rate (%)"),
                            rx.input(
                                value=ScenarioState.inflation_rate,
                                on_change=ScenarioState.set_inflation_rate,
                                type="number"
                            ),
                        ),
                        width="100%",
                    ),
                    rx.hstack(
                        rx.vstack(
                            rx.text("Years to Project"),
                            rx.input(
                                value=ScenarioState.years,
                                on_change=ScenarioState.set_years,
                                type="number"
                            ),
                        ),
                        rx.vstack(
                            rx.text("Withdrawal Rate (%)"),
                            rx.input(
                                value=ScenarioState.withdrawal_rate,
                                on_change=ScenarioState.set_withdrawal_rate,
                                type="number"
                            ),
                        ),
                        width="100%",
                    ),
                    rx.button("Run Simulation", on_click=ScenarioState.run_simulation, size="3"),
                    spacing="4",
                ),
                width="100%",
                margin_top="1em",
            ),
            
            # Results table
            rx.card(
                rx.heading("Projection Results", size="4"),
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Year"),
                            rx.table.column_header_cell("Net Worth (Nominal)"),
                            rx.table.column_header_cell("Net Worth (Real)"),
                            rx.table.column_header_cell("Passive Income"),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            ScenarioState.results,
                            lambda row: rx.table.row(
                                rx.table.cell(row["year"]),
                                rx.table.cell(row["net_worth_nominal"]),
                                rx.table.cell(row["net_worth_real"]),
                                rx.table.cell(row["passive_income"]),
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
        )
    )
