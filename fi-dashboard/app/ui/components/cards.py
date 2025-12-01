import reflex as rx

def metric_card(title: str, value: str, subtext: str = "", icon: str = "dollar-sign", color: str = "blue") -> rx.Component:
    return rx.card(
        rx.hstack(
            rx.vstack(
                rx.text(title, size="2", color="gray"),
                rx.heading(value, size="6"),
                rx.text(subtext, size="1", color=color),
                align_items="start",
            ),
            rx.spacer(),
            rx.icon(icon, size=24, color=color),
            width="100%",
            align_items="center",
        ),
        size="2",
        width="100%",
    )
