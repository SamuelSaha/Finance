"""
Activity Chart Component
Shows 30-day financial activity with net movement summary.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING, RADII, SHADOWS, TYPOGRAPHY

# Mock activity data
ACTIVITY_DATA = {
    "net_movement_30d": 2845.50,
    "total_income_30d": 4950.00,
    "total_expenses_30d": 2104.50,
    "transaction_count_30d": 127,
}

def activity_chart() -> rx.Component:
    """Activity chart with summary header and placeholder visualization."""
    return rx.vstack(
        # Header with metrics
        rx.hstack(
            rx.vstack(
                rx.text(
                    f"€{ACTIVITY_DATA['net_movement_30d']:,.2f}",
                    font_size="28px",
                    font_weight="700",
                    color=COLORS["text_main"],
                    letter_spacing="-0.03em",
                ),
                rx.text(
                    "Net Movement (30 days)",
                    font_size="13px",
                    color=COLORS["text_soft"],
                ),
                spacing="1",
                align="start",
            ),
            rx.spacer(),
            rx.vstack(
                rx.text(
                    f"Income: €{ACTIVITY_DATA['total_income_30d']:,.0f}",
                    font_size="12px",
                    color=COLORS["accent_teal"],
                ),
                rx.text(
                    f"Expenses: €{ACTIVITY_DATA['total_expenses_30d']:,.0f}",
                    font_size="12px",
                    color=COLORS["text_muted"],
                ),
                rx.text(
                    f"{ACTIVITY_DATA['transaction_count_30d']} transactions",
                    font_size="12px",
                    color=COLORS["text_soft"],
                ),
                spacing="1",
                align="end",
            ),
            width="100%",
            align="start",
        ),
        # Chart placeholder
        rx.box(
            rx.text("📊 Activity Chart", color=COLORS["text_soft"], font_size="32px"),
            bg=COLORS["accent_mint_soft"],
            border_radius="12px",
            height="200px",
            display="flex",
            align_items="center",
            justify_content="center",
            margin_top=SPACING["lg"],
            width="100%",
        ),
        width="100%",
    )
