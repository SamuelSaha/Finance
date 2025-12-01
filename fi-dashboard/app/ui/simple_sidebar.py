"""
Sidebar - Premium 10x Refinement
"""

import reflex as rx

def nav_link(icon: str, text: str, href: str = "/", active: bool = False) -> rx.Component:
    """Navigation link with premium styling"""
    return rx.link(
        rx.hstack(
            rx.icon(icon, size=18, color="#1F4A2F" if active else "#6B7280", stroke_width=2.5 if active else 2),
            rx.text(
                text, 
                font_size="14px", 
                font_weight="600" if active else "500",
                color="#1F4A2F" if active else "#6B7280"
            ),
            spacing="3",
            padding="10px 16px",
            border_radius="10px",
            background="rgba(95, 173, 129, 0.12)" if active else "transparent",
            width="100%",
            align="center",
            transition="all 0.2s cubic-bezier(0.4, 0, 0.2, 1)",
            _hover={
                "background": "rgba(95, 173, 129, 0.08)" if not active else "rgba(95, 173, 129, 0.15)",
                "color": "#1F4A2F"
            },
        ),
        href=href,
        text_decoration="none",
        width="100%",
    )

def simple_sidebar() -> rx.Component:
    """
    Sidebar matching the reference image exactly with premium details
    """
    return rx.vstack(
        # Logo Area
        rx.hstack(
            rx.box(
                rx.icon("leaf", size=20, color="white", stroke_width=2.5),
                background="linear-gradient(135deg, #3A6B50 0%, #2C523D 100%)",
                padding="8px",
                border_radius="10px",
                box_shadow="0 4px 6px -1px rgba(58, 107, 80, 0.2)",
            ),
            rx.text("Finance", font_size="18px", font_weight="700", color="#111827", letter_spacing="-0.02em"),
            spacing="3",
            padding="24px 20px",
            width="100%",
            align="center",
        ),
        
        # Navigation
        rx.vstack(
            rx.text("MENU", font_size="11px", font_weight="600", color="#9CA3AF", padding_x="16px", margin_bottom="4px"),
            nav_link("layout-dashboard", "Dashboard", "/", active=True),
            nav_link("bar-chart-3", "Cash Flow", "/cash-flow"),
            nav_link("trending-up", "Investments", "/investments"),
            nav_link("credit-card", "Debt & Credit", "/debt"),
            nav_link("file-text", "Planning", "/planning"),
            spacing="1",
            width="100%",
            padding_x="12px",
        ),
        
        rx.spacer(),
        
        # Bottom Section
        rx.vstack(
            rx.divider(margin_bottom="12px", border_color="rgba(0,0,0,0.05)"),
            nav_link("settings", "Settings", "/settings"),
            
            # User Profile
            rx.box(
                rx.hstack(
                    rx.avatar(fallback="HS", size="2", radius="full", src="/avatar.png"),
                    rx.vstack(
                        rx.text("Hell, Sam", font_size="13px", font_weight="600", color="#111827"),
                        rx.text("Pro Plan", font_size="11px", color="#6B7280"),
                        spacing="0",
                        align="start",
                    ),
                    rx.spacer(),
                    rx.icon("chevron-right", size=16, color="#9CA3AF"),
                    spacing="3",
                    width="100%",
                    align="center",
                ),
                padding="12px",
                margin_x="12px",
                margin_bottom="24px",
                border_radius="12px",
                border="1px solid rgba(0,0,0,0.05)",
                background="white",
                cursor="pointer",
                transition="all 0.2s",
                _hover={
                    "background": "#F9FAFB",
                    "border_color": "rgba(0,0,0,0.1)",
                    "transform": "translateY(-1px)",
                    "box_shadow": "0 2px 4px rgba(0,0,0,0.02)"
                },
            ),
            spacing="1",
            width="100%",
        ),
        
        height="100%",
        width="100%",
        background="#FDFDFD", # Slightly off-white for sidebar
        border_right="1px solid rgba(0,0,0,0.04)",
    )
