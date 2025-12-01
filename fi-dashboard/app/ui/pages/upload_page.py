import reflex as rx
from app.state.upload_state import UploadState
from app.ui.layout import layout

def upload_page() -> rx.Component:
    return layout(
        rx.vstack(
            rx.heading("Upload Data", size="6"),
            rx.text("Import your bank or broker exports here."),
            
            rx.divider(),
            
            rx.vstack(
                rx.text("Select Source:"),
                rx.select(
                    ["linxo", "trade_republic"],
                    value=UploadState.source,
                    on_change=UploadState.set_source,
                ),
                
                rx.text("Account ID (Temporary):"),
                rx.input(
                    value=UploadState.account_id,
                    on_change=UploadState.set_account_id
                ),
                
                rx.upload(
                    rx.vstack(
                        rx.button("Select File", color_scheme="mint"),
                        rx.text("Drag and drop files here or click to select"),
                    ),
                    id="upload1",
                    border="1px dotted rgb(107,99,246)",
                    padding="2em",
                ),
                
                rx.button(
                    "Upload & Process",
                    on_click=UploadState.handle_upload(rx.upload_files(upload_id="upload1")),
                    loading=UploadState.is_uploading,
                ),
                
                rx.text(UploadState.upload_result, color="blue"),
                
                spacing="4",
                align_items="start",
                width="100%",
                max_width="600px",
            ),
            spacing="5",
            padding="2em",
        )
    )
