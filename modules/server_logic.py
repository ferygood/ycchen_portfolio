import pandas as pd
from shiny import reactive, render

def load_data():
    df = pd.read_csv("data/portfolio.csv")
    return df

def server_logic(input, output, session, df):

    # reactive value: only update when Apply button is clicked
    filtered = reactive.value(df)

    @reactive.effect
    @reactive.event(input.apply_filter)
    def _():
        label = input.label_filter()
        if label == "All":
            filtered.set(df)
        else:
            filtered.set(df[df["label"] == label])

    @output
    @render.data_frame
    def portfolio_table():
        return filtered.get()
