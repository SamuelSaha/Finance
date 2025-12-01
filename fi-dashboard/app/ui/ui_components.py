"""
Reusable UI Components for FI Dashboard
Building blocks for the design system.
"""

import reflex as rx
from app.ui.design_tokens import COLORS, SPACING, RADII, SHADOWS, TYPOGRAPHY

# ============================================
# CARD COMPONENT
# ============================================

def card(*children, bg=COLORS["surface_card"], **props) -> rx.Component:
    """Generic card component with consistent styling."""
    return rx.box(
        *children,
        bg=bg,
        border_radius=RADII["md"],
        box_shadow=SHADOWS["sm"],
        padding_x=SPACING["xl"],
        padding_y=SPACING["lg"],
        **props,
    )


# ============================================
# CHIP / TAG COMPONENT
# ============================================

def chip(label: str, color=COLORS["surface_pill"], text_color=COLORS["text_muted"]) -> rx.Component:
    """Tag/label component with pill shape."""
    return rx.box(
        rx.text(
            label,
            font_size=TYPOGRAPHY["text_xs"],
            color=text_color,
            font_weight=TYPOGRAPHY["weight_medium"],
        ),
        padding_x="10px",
        padding_y="4px",
        border_radius=RADII["pill"],
        bg=color,
        display="inline-block",
    )


# ============================================
# SECTION HEADER
# ============================================

def section_header(title: str, action: rx.Component = None) -> rx.Component:
    """Consistent section titles with optional action links."""
    return rx.hstack(
        rx.text(
            title,
            font_size=TYPOGRAPHY["text_lg"],
            font_weight=TYPOGRAPHY["weight_semibold"],
            color=COLORS["text_main"],
        ),
        rx.spacer(),
        action if action else rx.box(),
        align="center",
        width="100%",
        margin_bottom=SPACING["md"],
    )


# ============================================
# NAVIGATION ITEM
# ============================================

def nav_item(label: str, icon: str, active: bool = False) -> rx.Component:
    """Sidebar navigation item with icon, label, and active state."""
    return rx.hstack(
        rx.icon(icon, size=18),
        rx.text(
            label,
            font_size=TYPOGRAPHY["text_md"],
        ),
        padding_x="14px",
        padding_y="6px",
        border_radius=RADII["pill"],
        cursor="pointer",
        bg="white" if active else "transparent",
        color=COLORS["text_main"] if active else COLORS["text_muted"],
        _hover={"bg": "rgba(255, 255, 255, 0.8)"},
        transition="all 0.2s ease",
        align="center",
        spacing="3",  # sm: 8px
    )


# ============================================
# ICON BUTTON
# ============================================

def icon_button(icon: str, **props) -> rx.Component:
    """Circular icon button for top bar."""
    return rx.box(
        rx.icon(icon, size=16, color=COLORS["text_muted"]),
        width="32px",
        height="32px",
        border_radius="50%",
        bg=COLORS["surface_pill"],
        display="flex",
        align_items="center",
        justify_content="center",
        cursor="pointer",
        _hover={"bg": "#e5e7ff"},
        transition="all 0.2s ease",
        **props,
    )


# ============================================
# SEARCH INPUT
# ============================================

def search_input(placeholder: str = "Search...") -> rx.Component:
    """Styled search field with pill shape."""
    return rx.box(
        rx.input(
            placeholder=placeholder,
            border_radius=RADII["pill"],
            bg=COLORS["surface_pill"],
            border="none",
            height="36px",
            font_size=TYPOGRAPHY["text_base"],
            padding_left="34px",
            padding_right="14px",
            width="100%",
            max_width="360px",
            _focus={"outline": "none", "box_shadow": "0 0 0 2px rgba(107, 158, 154, 0.2)"},
        ),
        position="relative",
    )


# ============================================
# INFO BLOCK (Expected Income)
# ============================================

def info_block(label: str, value: str, sublabel: str = "") -> rx.Component:
    """Small info card for 'Expected Income' section."""
    return rx.box(
        rx.vstack(
            rx.text(
                label,
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["text_soft"],
                text_transform="uppercase",
            ),
            rx.text(
                value,
                font_size=TYPOGRAPHY["text_xl"],
                font_weight=TYPOGRAPHY["weight_bold"],
                color=COLORS["text_main"],
            ),
            rx.text(
                sublabel,
                font_size=TYPOGRAPHY["text_sm"],
                color=COLORS["text_soft"],
            ) if sublabel else rx.box(),
            spacing="2",
            align="start",
        ),
        bg="white",
        border=f"1px solid {COLORS['border_subtle']}",
        border_radius=RADII["sm"],
        padding="14px 16px",
    )


# ============================================
# KPI CARD (Quick Overview)
# ============================================

def kpi_card(
    amount: str,
    label: str,
    gradient: str,
    chart_component: rx.Component = None,
) -> rx.Component:
    """Pastel gradient card for Quick Overview metrics."""
    return rx.box(
        rx.vstack(
            # Top row: amount + arrow icon
            rx.hstack(
                rx.text(
                    amount,
                    font_size=TYPOGRAPHY["text_2xl"],
                    font_weight=TYPOGRAPHY["weight_bold"],
                    color=COLORS["text_main"],
                    letter_spacing=TYPOGRAPHY["tracking_tight"],
                ),
                rx.spacer(),
                rx.box(
                    rx.icon("trending-up", size=14),
                    bg="rgba(255, 255, 255, 0.6)",
                    border_radius=RADII["pill"],
                    padding="4px 8px",
                ),
                width="100%",
                align="center",
            ),
            # Label
            rx.text(
                label,
                font_size=TYPOGRAPHY["text_base"],
                color=COLORS["text_muted"],
                margin_top=SPACING["sm"],
            ),
            # Chart placeholder
            chart_component if chart_component else rx.box(
                bg="rgba(255, 255, 255, 0.3)",
                border_radius=SPACING["md"],
                height="38px",
                margin_top=SPACING["sm"],
            ),
            spacing="2",  # xs: 4px
            align="start",
        ),
        background=gradient,
        border_radius=RADII["md"],
        padding="16px 18px",
        box_shadow=SHADOWS["sm"],
        width="100%",
        max_width="200px",
    )


# ============================================
# CONTACT ITEM
# ============================================

def contact_item(name: str, timestamp: str, amount: str = "", category: str = "") -> rx.Component:
    """Rounded contact row with avatar, transaction info, and action buttons."""
    return rx.hstack(
        # Left: avatar + info
        rx.hstack(
            rx.box(
                rx.text(name[0], color="white", font_weight=TYPOGRAPHY["weight_semibold"]),
                width="36px",
                height="36px",
                border_radius="50%",
                bg=COLORS["accent_teal"],
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.vstack(
                rx.text(
                    name,
                    font_size=TYPOGRAPHY["text_md"],
                    font_weight=TYPOGRAPHY["weight_semibold"],
                    color=COLORS["text_main"],
                ),
                rx.hstack(
                    rx.text(
                        timestamp,
                        font_size=TYPOGRAPHY["text_sm"],
                        color=COLORS["text_soft"],
                    ),
                    rx.text(
                        f"{amount} {category}" if amount else "",
                        font_size=TYPOGRAPHY["text_sm"],
                        color=COLORS["text_muted"],
                    ) if amount else rx.box(),
                    spacing="2",
                ),
                spacing="1",
                align="start",
            ),
            spacing="3",  # sm: 8px
        ),
        align="center",
        width="100%",
    )

# ============================================
# CHART CARD (Enforced Layout)
# ============================================

def chart_card(
    title: str,
    content: rx.Component,
    controls: rx.Component = None,
    footer: rx.Component = None,
    min_height: str = "360px",
    chart_height: str = "260px",
    **props
) -> rx.Component:
    """
    Standardized card for charts with explicit layout rules.
    Header: Fixed height row.
    Chart Area: Min height enforced.
    """
    return rx.box(
        rx.vstack(
            # Header
            rx.hstack(
                rx.text(title, font_weight="600", font_size="16px", color="#111827"),
                rx.spacer(),
                controls if controls else rx.box(),
                rx.icon("ellipsis", size=18, color="#9CA3AF", cursor="pointer"),
                justify="between",
                width="100%",
                align="center",
                height="48px", # Fixed header height
                margin_bottom="16px",
            ),
            # Content
            rx.box(
                content,
                width="100%",
                min_height=chart_height,
                flex="1",
            ),
            # Footer
            rx.box(
                footer,
                width="100%",
                margin_top="12px",
                padding_top="12px",
                border_top="1px solid #F3F4F6",
            ) if footer else rx.box(),
            
            spacing="0",
            width="100%",
            height="100%",
        ),
        bg="white",
        padding="24px",
        border_radius="20px",
        border="1px solid #F3F4F6",
        box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.02)",
        min_height=min_height,
        display="flex",
        flex_direction="column",
        **props
    )

# Alias for backward compatibility if needed, but we should migrate
standard_card = chart_card

# ============================================
# METRIC CARD
# ============================================

def metric_card(
    title: str,
    value: str,
    sub_text: str = None,
    sub_text_color: str = "gray",
    chart: rx.Component = None,
    bg_color: str = "white",
    text_color: str = "#111827",
) -> rx.Component:
    """Standardized Metric/KPI Card."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(title, color=text_color, font_size="14px", font_weight="500", opacity=0.9),
                rx.icon("ellipsis", color=text_color, size=18, opacity=0.5, cursor="pointer"),
                justify="between",
                width="100%",
            ),
            rx.hstack(
                rx.vstack(
                    rx.text(value, color=text_color, font_size="28px", font_weight="700", line_height="1.1", letter_spacing="-0.02em"),
                    rx.text(sub_text, color=sub_text_color, font_size="13px", font_weight="500") if sub_text else rx.box(),
                    spacing="1",
                    align="start",
                ),
                rx.box(
                    chart,
                    height="40px",
                    width="80px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ) if chart else rx.box(),
                justify="between",
                width="100%",
                align="end",
            ),
            spacing="4",
            width="100%",
            height="100%",
        ),
        background=bg_color,
        border_radius="16px",
        padding="24px",
        border="1px solid #F3F4F6",
        box_shadow="0 2px 4px rgba(0,0,0,0.02)",
        height="150px",
    )

def time_range_picker(options: list[str], selected: str, on_change=None) -> rx.Component:
    """Standardized time range picker."""
    return rx.hstack(
        *[
            rx.text(
                opt,
                font_size="12px",
                font_weight="600",
                color="#065F46" if opt == selected else "#6B7280",
                cursor="pointer",
                bg="#D1FAE5" if opt == selected else "transparent",
                padding="4px 12px",
                border_radius="6px",
                _hover={"bg": "#F3F4F6" if opt != selected else "#D1FAE5"},
            )
            for opt in options
        ],
        spacing="2",
        align="center",
    )
