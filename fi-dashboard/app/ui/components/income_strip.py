"""
Income Expectation Strip Component
Displays expected income from various sources with progress indicators.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING, RADII, SHADOWS, TYPOGRAPHY

# Mock data for income sources
INCOME_SOURCES = [
    {"name": "Salary", "expected": 3500.00, "received": 3500.00, "period": "Current Month"},
    {"name": "Freelance", "expected": 1200.00, "received": 890.00, "period": "Current Month"},
    {"name": "Passive Income", "expected": 250.00, "received": 250.00, "period": "Current Month"},
]

def income_source_card(name: str, expected: float, received: float, period: str) -> rx.Component:
    """Individual income source card with progress indicator."""
    received_pct = (received / expected * 100) if expected > 0 else 0
    
    return rx.box(
        rx.vstack(
            rx.text(
                f"Expected from {name}",
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["text_soft"],
                text_transform="uppercase",
            ),
            rx.text(
                f"€{expected:,.2f}",
                font_size=TYPOGRAPHY["text_xl"],
                font_weight=TYPOGRAPHY["weight_bold"],
                color=COLORS["text_main"],
            ),
            rx.text(
                period,
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["text_soft"],
            ),
            # Progress bar
            rx.box(
                rx.box(
                    width=f"{received_pct}%",
                    height="100%",
                    bg=COLORS["accent_teal"],
                    border_radius="4px",
                ),
                width="100%",
                height="4px",
                bg=COLORS["border_subtle"],
                border_radius="4px",
                margin_top=SPACING["sm"],
            ),
            rx.text(
                f"€{received:,.2f} ({received_pct:.0f}% received)",
                font_size=TYPOGRAPHY["text_xs"],
                color=COLORS["text_muted"],
                margin_top=SPACING["xs"],
            ),
            spacing="1",
            align="start",
        ),
        bg="white",
        border=f"1px solid {COLORS['border_subtle']}",
        border_radius=RADII["sm"],
        padding="14px 16px",
        width="100%",
    )

def expected_monthly_income_card() -> rx.Component:
    """Summary card for total expected monthly income."""
    total_expected = sum(source["expected"] for source in INCOME_SOURCES)
    total_received = sum(source["received"] for source in INCOME_SOURCES)
    delta_pct = 5.2  # Mock delta vs last month
    
    return rx.box(
        rx.vstack(
            rx.text(
                "Expected Monthly Income",
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["text_soft"],
                text_transform="uppercase",
            ),
            rx.text(
                f"€{total_expected:,.0f}",
                font_size=TYPOGRAPHY["text_xl"],
                font_weight=TYPOGRAPHY["weight_bold"],
                color=COLORS["text_main"],
            ),
            rx.text(
                f"+{delta_pct}%",
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["accent_teal"],
            ),
            spacing="1",
            align="start",
        ),
        bg="white",
        border=f"1px solid {COLORS['border_subtle']}",
        border_radius=RADII["sm"],
        padding="14px 16px",
        width="100%",
    )

def expected_income_strip() -> rx.Component:
    """Responsive grid of income expectation cards."""
    return rx.grid(
        *[income_source_card(s["name"], s["expected"], s["received"], s["period"]) for s in INCOME_SOURCES],
        expected_monthly_income_card(),
        columns="4",  # Fixed 4 columns, cards will wrap on smaller screens
        spacing="5",  # lg: 16px
        width="100%",
    )
