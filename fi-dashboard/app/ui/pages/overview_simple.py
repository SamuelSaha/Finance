"""
Simplified Overview Page - Working version without complex conditionals
"""

import reflex as rx
from app.ui.ui_components import card
from app.ui.design_tokens import COLORS

def simple_stat_card(title: str, big_number: str, delta_text: str, insight: str) -> rx.Component:
    """Simplified stat card without conditionals"""
    return card(
        rx.vstack(
            rx.hstack(
                rx.text(title, font_size="14px", font_weight="500", color=COLORS["text_secondary"]),
                rx.text("•••", font_size="16px", color=COLORS["text_tertiary"]),
                justify="between",
                width="100%",
            ),
            rx.text(big_number, font_size="32px", font_weight="700", color=COLORS["text_primary"]),
            rx.text(delta_text, font_size="14px", font_weight="500", color=COLORS["positive"]),
            rx.text(insight, font_size="12px", color=COLORS["text_tertiary"], margin_top="8px"),
            spacing="3",
            width="100%",
            align="start",
        ),
        _hover={"box_shadow": f"0 4px 12px {COLORS['shadow']}"},
        cursor="pointer",
        transition="all 0.2s",
    )


def overview_simple() -> rx.Component:
    """Simplified overview page that will actually run"""
    
    return rx.vstack(
        #  Top Level Header
        rx.heading("Finance Overview", font_size="28px", font_weight="700", margin_bottom="24px"),
       
        # Section 1: Top Stat Cards
        rx.grid(
            simple_stat_card(
                title="Net Worth",
                big_number="$45,234",
                delta_text="+$2,150 (+5.0%)",
                insight="Up $2,150 vs last month",
            ),
            simple_stat_card(
                title="Cash on Hand",
                big_number="$12,450",
                delta_text="4.2 months runway",
                insight="Emergency fund: 70% of target",
            ),
            simple_stat_card(
                title="Cash Flow",
                big_number="+$1,275",
                delta_text="Income $4,250 · Expenses $2,975",
                insight="Savings rate: 30%",
            ),
            simple_stat_card(
                title="Credit Health",
                big_number="18%",
                delta_text="Utilization: $1,350 / $7,500",
                insight="Credit health: Excellent",
            ),
            simple_stat_card(
                title="Goals Progress",
                big_number="2 / 3",
                delta_text="On track",
                insight="Emergency Fund & House on track",
            ),
            simple_stat_card(
                title="Investments",
                big_number="$28,450",
                delta_text="+$325 (+1.2%)",
                insight="Portfolio up today",
            ),
            columns=rx.breakpoints(initial="1", sm="2", lg="3", xl="6"),
            spacing="4",
            width="100%",
        ),
        
        # Section 2: Charts and Cards
        rx.grid(
            # Main Chart
            card(
                rx.vstack(
                    rx.heading("Net Worth Over Time", size="4"),
                    rx.box(
                        height="300px",
                        width="100%",
                        background=COLORS["bg_tertiary"],
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    spacing="4",
                    width="100%",
                ),
                min_height="400px",
            ),
            
            # Cards Section
            card(
                rx.vstack(
                    rx.heading("My Cards", size="4"),
                    rx.box(
                        rx.vstack(
                            rx.text("Credit Card", font_size="12px", color="white"),
                            rx.text("VISA", font_size="16px", font_weight="700", color="white"),
                            rx.spacer(),
                            rx.text("Theresa Webb", font_size="12px", color="white"),
                            rx.text("1234 5678 9012 3456", font_size="14px", color="white"),
                            spacing="2",
                            height="100%",
                        ),
                        background="linear-gradient(135deg, #5FAD81 0%, #4A9168 100%)",
                        border_radius="12px",
                        padding="20px",
                        height="160px",
                        width="100%",
                    ),
                    rx.vstack(
                        rx.text("Spending Limit", font_size="12px", color=COLORS["text_secondary"]),
                        rx.text("$3,050", font_size="24px", font_weight="700"),
                        rx.text("used from $8,000", font_size="14px", color=COLORS["text_tertiary"]),
                        spacing="2",
                        margin_top="16px",
                    ),
                    spacing="4",
                    width="100%",
                )
            ),
            
            columns=rx.breakpoints(initial="1", lg="2"),
            spacing="4",
            width="100%",
        ),
        
        # Section 3: Summary and Transactions
        rx.grid(
            # Summary
            card(
                rx.vstack(
                    rx.heading("Summary", size="4"),
                    rx.text("Total expenses this month: $2,975", font_size="14px"),
                    rx.text("Top category: Housing – $1,200 (40%)", font_size="12px", color=COLORS["text_secondary"]),
                    rx.text("$125 under budget", font_size="12px", color=COLORS["positive"]),
                    spacing="4",
                    width="100%",
                )
            ),
            
            # Transactions
            card(
                rx.vstack(
                    rx.heading("Recent Transactions", size="4"),
                    rx.vstack(
                        rx.hstack(
                            rx.text("Cameron Williamson", font_size="14px"),
                            rx.spacer(),
                            rx.text("$60", font_size="14px", font_weight="500"),
                            width="100%",
                        ),
                        rx.hstack(
                            rx.text("Brooklyn Simmons", font_size="14px"),
                            rx.spacer(),
                            rx.text("$100", font_size="14px", font_weight="500"),
                            width="100%",
                        ),
                        spacing="3",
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
