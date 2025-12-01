import reflex as rx

def circular_progress(percentage: int, title: str, color: str = "blue") -> rx.Component:
    """Circular progress gauge - percentage should be 0-100 integer"""
    return rx.vstack(
        rx.heading(title, size="3"),
        rx.text(f"{percentage}%", size="5", weight="bold"),
        rx.progress(value=percentage, max=100, color_scheme=color),
        align="center",
        spacing="2",
    )

def progress_bar(percentage: int, title: str, color: str = "blue") -> rx.Component:
    """Linear progress bar - percentage should be 0-100 integer"""
    return rx.vstack(
        rx.text(title, size="3"),
        rx.progress(value=percentage, max=100, color_scheme=color),
        rx.text(f"{percentage}%", size="2"),
        spacing="2",
        width="100%",
    )
