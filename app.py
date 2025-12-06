from shiny import App
from modules.ui_components import layout_ui
from modules.server_logic import load_data, server_logic

df = load_data()
labels = sorted(df["Label"].unique())

app_ui = layout_ui(labels)

app = App(
    ui=app_ui,
    server=lambda input, output, session: server_logic(input, output, session, df)
)
