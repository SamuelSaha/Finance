import reflex as rx

def alert_row(message: str, tone: str = "info") -> rx.Component:
    """Simple alert row using a card + icon."""
    bg_color = {
        "info": "#e0f2fe",      # light blue
        "warning": "#fef9c3",   # light yellow
        "danger": "#fee2e2",    # light red
        "success": "#dcfce7",   # light green
    }.get(tone, "#e0f2fe")

    return rx.card(
        rx.hstack(
            rx.icon(tag="circle_help"),   # valid Radix icon
            rx.text(message),
        ),
        bg=bg_color,
        padding="8px 12px",
        width="100%",
    )
