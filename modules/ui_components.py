from shiny import ui

def layout_ui(labels):
    return ui.page_sidebar(
        ui.sidebar(
            ui.input_select("label_filter", "Label", choices=["All"] + labels),
            ui.input_action_button("apply_filter", "Apply"),
            bg="#f8f8f8",
            open="closed"
        ),
        ui.h2("Yao-Chung Chen Portfolio"),
        ui.output_data_frame("portfolio_table")
    )
