"""
Full Width/Height Layout - Premium
"""

import reflex as rx
from app.ui.simple_sidebar import simple_sidebar

def full_width_layout(page_content: rx.Component) -> rx.Component:
    """
    Full width/height layout with sidebar
    """
    return rx.box(
        rx.flex(
            # Left: Sidebar (fixed width 260px)
            rx.box(
                simple_sidebar(),
                width="260px",
                height="100vh",
                background="#FDFDFD",
                flex_shrink="0",
                display=["none", "none", "block"],
                border_right="1px solid rgba(0,0,0,0.04)",
                z_index="10",
            ),
            
            # Right: Main content (full remaining space)
            rx.box(
                page_content,
                flex="1",
                height="100vh",
                overflow_y="auto",
                background="#F9FAFB",
            ),
            
            width="100vw",
            height="100vh",
            overflow="hidden",
        ),
        width="100%",
        height="100%",
        overflow="hidden",
        font_family='Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif',
    )
