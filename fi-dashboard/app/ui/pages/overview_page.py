"""
Overview / Home Dashboard Page
Implements the super-detailed finance dashboard as specified
"""

import reflex as rx
from app.ui.ui_components import card
from app.ui.design_tokens import COLORS, SPACING



def stat_card(
    title: str,
    big_number: str,
    delta_text: str,
    delta_positive: bool,
    insight: str,
    progress_info: str = None,
    progress_value: float = None,
    progress_max: float = None,
) -> rx.Component:
    """
    Reusable stat card component
    Each card shows: key number, comparison vs prior period, one-line insight
    """
    return card(
        rx.vstack(
            # Header
            rx.hstack(
                rx.text(title, font_size="14px", font_weight="500", color=COLORS["text_secondary"]),
                rx.icon("more-vertical", size=16, color=COLORS["text_tertiary"]),
                justify="between",
                width="100%",
            ),
            
            # Big Number
            rx.text(big_number, font_size="32px", font_weight="700", color=COLORS["text_primary"]),
            
            # Delta with icon
            rx.hstack(
                rx.icon(
                    "trending-up" if delta_positive else "trending-down",
                    size=16,
                    color=COLORS["positive"] if delta_positive else COLORS["negative"]
                ),
                rx.text(
                    delta_text,
                    font_size="14px",
                    font_weight="500",
                    color=COLORS["positive"] if delta_positive else COLORS["negative"]
                ),
                spacing="2",
            ),
            
            # Insight
            rx.text(insight, font_size="12px", color=COLORS["text_tertiary"], margin_top="8px"),
            
            # Optional Progress Bar (for emergency fund runway, etc.)
            rx.cond(
                progress_info,
                rx.vstack(
                    rx.text(progress_info, font_size="12px", color=COLORS["text_secondary"]),
                    rx.box(
                        rx.box(
                            width=f"{min(100, (progress_value / progress_max * 100) if progress_max else 0)}%",
                            height="6px",
                            background=rx.cond(
                                (progress_value / progress_max) >= 1.0,
                                COLORS["positive"],
                                rx.cond(
                                    (progress_value / progress_max) >= 0.5,
                                    COLORS["warning"],
                                    COLORS["negative"]
                                )
                            ) if progress_max else COLORS["positive"],
                            border_radius="3px",
                        ),
                        width="100%",
                        height="6px",
                        background=COLORS["bg_tertiary"],
                        border_radius="3px",
                        margin_top="4px",
                    ),
                    width="100%",
                    margin_top="12px",
                    spacing="2",
                ),
                rx.box(),
            ),
            
            spacing="3",
            width="100%",
            align="start",
        ),
        _hover={"box_shadow": f"0 4px 12px {COLORS['shadow']}"},
        cursor="pointer",
        transition="all 0.2s",
    )


def overview_page() -> rx.Component:
    """
    Main Overview/Home Dashboard Page
    Features:
    - Top stat cards (Net Worth, Cash Runway, Monthly Cash Flow, Credit Health)
    - Main chart (Wealth & Cash Flow Over Time with tabs)
    - Right side card (Debt & Cards Snapshot)
    - Bottom row (Summary + Transactions)
    """
    
    return rx.vstack(
        # Section 1: Top Stat Cards (4-6 cards)
        rx.grid(
            # Card 1: Net Worth
            stat_card(
                title="Net Worth",
                big_number="$45,234",
                delta_text="+$2,150 (+5.0%)",
                delta_positive=True,
                insight="Up $2,150 vs last month",
            ),
            
            # Card 2: Cash on Hand & Runway
            stat_card(
                title="Cash on Hand & Runway",
                big_number="$12,450",
                delta_text="4.2 months (essential)",
                delta_positive=True,
                insight="Emergency fund: 70% of target",
                progress_info="Emergency fund: 4.2 / 6 months",
                progress_value=4.2,
                progress_max=6.0,
            ),
            
            # Card 3: This Month's Cash Flow
            stat_card(
                title="This Month's Cash Flow",
                big_number="+$1,275",
                delta_text="Income $4,250 · Expenses $2,975",
                delta_positive=True,
                insight="Savings rate: 30%",
            ),
            
            # Card 4: Credit Health
            stat_card(
                title="Credit Health",
                big_number="18%",
                delta_text="Cards balance: $1,350 / $7,500",
                delta_positive=True,
                insight="Credit health: Excellent (<20%)",
            ),
            
            # Card 5: Progress to Goals (Optional)
            stat_card(
                title="Progress to Goals",
                big_number="2 / 3",
                delta_text="On track",
                delta_positive=True,
                insight="Emergency Fund & House Down Payment on track",
            ),
            
            # Card 6: Investments Today (Optional)
            stat_card(
                title="Investments Today",
                big_number="$28,450",
                delta_text="+$325 (+1.2%)",
                delta_positive=True,
                insight="Portfolio up today",
            ),
            
            columns=rx.breakpoints(initial="1", sm="2", lg="3", xl="6"),
            spacing="4",
            width="100%",
        ),
        
        # Section 2: Main Content Area (Chart + Cards Side Panel)
        rx.grid(
            # Main Chart Area
            card(
                rx.vstack(
                    # Chart Header with Tabs
                    rx.hstack(
                        rx.text("Wealth & Cash Flow Over Time", font_size="18px", font_weight="600"),
                        rx.hstack(
                            rx.button("Net Worth", size="sm", variant="soft", color_scheme="teal"),
                            rx.button("Cash Flow", size="sm", variant="ghost"),
                            rx.button("Spending", size="sm", variant="ghost"),
                            spacing="2",
                        ),
                        rx.hstack(
                            rx.select(["3M", "6M", "1Y", "3Y", "Max"], default_value="1Y", size="sm"),
                            rx.button(rx.icon("filter"), size="sm", variant="ghost"),
                            spacing="2",
                        ),
                        width="100%",
                        justify="between",
                    ),
                    
                    # Chart Placeholder (would integrate actual chart component)
                    rx.box(
                        rx.recharts.line_chart(
                            rx.recharts.line(
                                data_key="value",
                                stroke=COLORS["accent_teal"],
                                stroke_width=2,
                            ),
                            rx.recharts.x_axis(data_key="month"),
                            rx.recharts.y_axis(),
                            rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
                            rx.recharts.graphing_tooltip(),
                            data=[
                                {"month": "Jan", "value": 42000},
                                {"month": "Feb", "value": 42500},
                                {"month": "Mar", "value": 42800},
                                {"month": "Apr", "value": 42200},
                                {"month": "May", "value": 43000},
                                {"month": "Jun", "value": 43500},
                                {"month": "Jul", "value": 43700},
                                {"month": "Aug", "value": 43900},
                                {"month": "Sep", "value": 44200},
                                {"month": "Oct", "value": 44500},
                                {"month": "Nov", "value": 44800},
                                {"month": "Dec", "value": 45234},
                            ],
                            width="100%",
                            height=300,
                        ),
                        width="100%",
                    ),
                    
                    spacing="4",
                    width="100%",
                ),
                min_height="400px",
            ),
            
            # Right Side: Debt & Cards Snapshot
            rx.vstack(
                # My Cards Section
                card(
                    rx.vstack(
                        rx.hstack(
                            rx.text("My Cards", font_size="16px", font_weight="600"),
                            rx.icon("more-vertical", size=16),
                            width="100%",
                            justify="between",
                        ),
                        
                        # Credit Card Visual
                        rx.box(
                            rx.vstack(
                                rx.hstack(
                                    rx.text("Credit Card", font_size="12px", color="white", opacity="0.8"),
                                    rx.text("VISA", font_size="16px", font_weight="700", color="white"),
                                    width="100%",
                                    justify="between",
                                ),
                                rx.spacer(),
                                rx.text("Theresa Webb", font_size="12px", color="white", opacity="0.9"),
                                rx.text("1234 5678 9012 3456", font_size="14px", color="white", font_weight="500"),
                                spacing="2",
                                height="100%",
                            ),
                            background="linear-gradient(135deg, #5FAD81 0%, #4A9168 100%)",
                            border_radius="12px",
                            padding="20px",
                            height="160px",
                            width="100%",
                        ),
                        
                        # Card Stats
                        rx.vstack(
                            rx.text("Spending Limit", font_size="12px", color=COLORS["text_secondary"]),
                            rx.hstack(
                                rx.text("$3,050", font_size="24px", font_weight="700"),
                                rx.text("used from $8000", font_size="14px", color=COLORS["text_tertiary"]),
                                spacing="2",
                                align="baseline",
                            ),
                            
                            # Progress bar
                            rx.box(
                                rx.box(
                                    width="38%",  # $3050 / $8000 = 38%
                                    height="8px",
                                    background=COLORS["accent_teal"],
                                    border_radius="4px",
                                ),
                                width="100%",
                                height="8px",
                                background=COLORS["bg_tertiary"],
                                border_radius="4px",
                                margin_top="8px",
                            ),
                            
                            spacing="2",
                            width="100%",
                            margin_top="16px",
                        ),
                        
                        # Quick Actions
                        rx.vstack(
                            rx.hstack(
                                rx.icon("credit-card", size=16),
                                rx.text("Card Information", font_size="14px"),
                                rx.spacer(),
                                rx.icon("chevron-right", size=16),
                                width="100%",
                                padding="12px",
                                background=COLORS["bg_secondary"],
                                border_radius="8px",
                                cursor="pointer",
                                _hover={"background": COLORS["bg_tertiary"]},
                            ),
                            rx.hstack(
                                rx.icon("shield", size=16),
                                rx.text("Security & Privacy", font_size="14px"),
                                rx.spacer(),
                                rx.icon("chevron-right", size=16),
                                width="100%",
                                padding="12px",
                                background=COLORS["bg_secondary"],
                                border_radius="8px",
                                cursor="pointer",
                                _hover={"background": COLORS["bg_tertiary"]},
                            ),
                            rx.hstack(
                                rx.icon("sliders", size=16),
                                rx.text("Controls & Limits", font_size="14px"),
                                rx.spacer(),
                                rx.icon("chevron-right", size=16),
                                width="100%",
                                padding="12px",
                                background=COLORS["bg_secondary"],
                                border_radius="8px",
                                cursor="pointer",
                                _hover={"background": COLORS["bg_tertiary"]},
                            ),
                            spacing="2",
                            width="100%",
                            margin_top="12px",
                        ),
                        
                        spacing="4",
                        width="100%",
                    )
                ),
                width="100%",
                spacing="4",
            ),
            
            columns=rx.breakpoints(initial="1", lg="3"),
            column_span=rx.breakpoints(initial="1", lg=[2, 1]),
            spacing="4",
            width="100%",
        ),
        
        # Section 3: Bottom Row - Summary + Transactions
        rx.grid(
            # Summary (Spending & Budget Overview)
            card(
                rx.vstack(
                    rx.hstack(
                        rx.text("Summary", font_size="18px", font_weight="600"),
                        rx.icon("more-vertical", size=16),
                        width="100%",
                        justify="between",
                    ),
                    
                    # Donut Chart
                    rx.box(
                        rx.recharts.pie_chart(
                            rx.recharts.pie(
                                data=[
                                    {"name": "Housing", "value": 1200, "fill": "#5FAD81"},
                                    {"name": "Food", "value": 650, "fill": "#7EC19B"},
                                    {"name": "Transport", "value": 450, "fill": "#A2D5BD"},
                                    {"name": "Entertainment", "value": 375, "fill": "#C5E8DC"},
                                    {"name": "Other", "value": 300, "fill": "#E8F5F0"},
                                ],
                                data_key="value",
                                name_key="name",
                                cx="50%",
                                cy="50%",
                                inner_radius=60,
                                outer_radius=100,
                            ),
                            rx.recharts.graphing_tooltip(),
                            width="100%",
                            height=250,
                        ),
                        width="100%",
                    ),
                    
                    # Summary Text
                    rx.vstack(
                        rx.text("Total expenses this month: $2,975", font_size="14px", font_weight="500"),
                        rx.text("Top category: Housing – $1,200 (40% of total)", font_size="12px", color=COLORS["text_secondary"]),
                        rx.text("You're $125 under your planned budget", font_size="12px", color=COLORS["positive"]),
                        spacing="1",
                        width="100%",
                    ),
                    
                    # Budget vs Actual Mini-bars
                    rx.vstack(
                        # Housing
                        rx.hstack(
                            rx.text("Housing", font_size="12px", width="80px"),
                            rx.box(
                                rx.box(
                                    width="96%",  # $1200 / $1250 = 96%
                                    height="100%",
                                    background=COLORS["accent_teal"],
                                    border_radius="2px",
                                ),
                                width="100%",
                                height="6px",
                                background=COLORS["bg_tertiary"],
                                border_radius="2px",
                                flex="1",
                            ),
                            rx.text("$1,200 / $1,250", font_size="11px", color=COLORS["text_tertiary"]),
                            width="100%",
                            spacing="2",
                        ),
                        # Food
                        rx.hstack(
                            rx.text("Food", font_size="12px", width="80px"),
                            rx.box(
                                rx.box(
                                    width="92%",  # $650 / $700 = 92%
                                    height="100%",
                                    background=COLORS["accent_teal"],
                                    border_radius="2px",
                                ),
                                width="100%",
                                height="6px",
                                background=COLORS["bg_tertiary"],
                                border_radius="2px",
                                flex="1",
                            ),
                            rx.text("$650 / $700", font_size="11px", color=COLORS["text_tertiary"]),
                            width="100%",
                            spacing="2",
                        ),
                        spacing="2",
                        width="100%",
                        margin_top="12px",
                    ),
                    
                    spacing="4",
                    width="100%",
                )
            ),
            
            # Transactions & Invoices
            card(
                rx.vstack(
                    # Header
                    rx.hstack(
                        rx.text("Transaction & Invoices", font_size="18px", font_weight="600"),
                        rx.hstack(
                            rx.input(
                                placeholder="Search...",
                                size="sm",
                            ),
                            rx.button(rx.icon("filter"), size="sm", variant="ghost"),
                            spacing="2",
                        ),
                        width="100%",
                        justify="between",
                    ),
                    
                    # Transactions Table
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell("Name"),
                                rx.table.column_header_cell("Date"),
                                rx.table.column_header_cell("Amount"),
                                rx.table.column_header_cell("Account"),
                                rx.table.column_header_cell("Status"),
                            ),
                        ),
                        rx.table.body(
                            rx.table.row(
                                rx.table.cell(
                                    rx.hstack(
                                        rx.avatar(fallback="CW", size="sm"),
                                        rx.text("Cameron Williamson", font_size="14px"),
                                        spacing="2",
                                    )
                                ),
                                rx.table.cell(rx.text("15 Dec, 2024 13:05 PM", font_size="12px", color=COLORS["text_secondary"])),
                                rx.table.cell(rx.text("$60", font_size="14px", font_weight="500")),
                                rx.table.cell(
                                    rx.badge("····3456", variant="soft", color_scheme="teal")
                                ),
                                rx.table.cell(
                                    rx.badge("Success", variant="soft", color_scheme="green")
                                ),
                            ),
                            rx.table.row(
                                rx.table.cell(
                                    rx.hstack(
                                        rx.avatar(fallback="BS", size="sm"),
                                        rx.text("Brooklyn Simmons", font_size="14px"),
                                        spacing="2",
                                    )
                                ),
                                rx.table.cell(rx.text("14 Dec, 2024 13:05 PM", font_size="12px", color=COLORS["text_secondary"])),
                                rx.table.cell(rx.text("$100", font_size="14px", font_weight="500")),
                                rx.table.cell(
                                    rx.badge("····3456", variant="soft", color_scheme="teal")
                                ),
                                rx.table.cell(
                                    rx.badge("Pending", variant="soft", color_scheme="orange")
                                ),
                            ),
                        ),
                        width="100%",
                    ),
                    
                    spacing="4",
                    width="100%",
                )
            ),
            
            columns=rx.breakpoints(initial="1", lg="2"),
            spacing="4",
            width="100%",
        ),
        
        spacing="6",
        width="100%",
        padding="24px",
    )
