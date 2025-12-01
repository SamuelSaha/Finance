import reflex as rx

def net_worth_chart(data: list) -> rx.Component:
    return rx.recharts.area_chart(
        rx.recharts.area(
            data_key="value",
            stroke="#8884d8",
            fill="#8884d8",
        ),
        rx.recharts.x_axis(data_key="date"),
        rx.recharts.y_axis(),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        data=data,
        height=300,
    )

def cashflow_chart(data: list) -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.bar(
            data_key="income",
            fill="#48BB78",
            name="Income",
        ),
        rx.recharts.bar(
            data_key="expenses",
            fill="#F56565",
            name="Expenses",
        ),
        rx.recharts.x_axis(data_key="date"),
        rx.recharts.y_axis(),
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.tooltip(),
        rx.recharts.legend(),
        data=data,
        height=300,
    )
