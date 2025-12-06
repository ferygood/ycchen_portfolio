from shiny import ui

def layout_ui(labels):
    return ui.page_sidebar(
        ui.sidebar(
            # -- Label filter --
            ui.input_select("label_filter", "Label", choices=["All"] + labels),
            
            # -- Date range filter --
            ui.input_date("start_date", "Start Date", value="2022-01-01"),
            ui.input_date("end_date", "End Date", value=None),
            
            ui.input_action_button("apply_filter", "Apply"),
            bg="#f8f8f8",
            open="closed",
            id="sidebar"
        ),
        ui.h2("Yao-Chung Chen, PhD"),
        ui.h6("yaochung.chen@outlook.com"),
        ui.h6("version: v2025.01"),
        ui.output_data_frame("portfolio_table"),

        # 
        ui.tags.script(
            """
            Shiny.addCustomMessageHandler("close_sidebar", function(msg) {
                const sb = document.querySelector("aside[data-shiny-id='sidebar']");
                if (sb && sb.classList.contains("sidebar-open")) {
                    sb.classList.remove("sidebar-open");
                }
            });
            """
        )
    )
