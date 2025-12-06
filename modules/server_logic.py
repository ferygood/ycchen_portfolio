import pandas as pd
from shiny import reactive, render, ui

def load_data():
    df = pd.read_csv("data/portfolio.tsv", sep='\t').copy()

    # --- add link to project value ---
    df["Project"] = df.apply(
        lambda row: ui.HTML(f'<a href="{row["Link"]}" target="_blank">{row["Project"]}</a>'), 
        axis=1
    )
    df.drop(columns=["Link"], inplace=True)

    # -- convert datetime --
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    return df

def server_logic(input, output, session, df):

    # reactive value: only update when Apply button is clicked
    filtered = reactive.value(df)

    @reactive.effect
    @reactive.event(input.apply_filter)
    def _():
        temp = df.copy()
        
        # -- filter by Label --
        label = input.label_filter()
        if label != "All":
            temp = temp[temp["Label"] == label]
        
        # -- filter by Date range --
        start = input.start_date()
        end = input.end_date()
        if start is not None:
            start = pd.to_datetime(start)
            temp = temp[temp["Date"] >= pd.to_datetime(start)]
        if end is not None:
            end = pd.to_datetime(end)
            temp = temp[temp["Date"] <= pd.to_datetime(end)] 

        filtered.set(temp)    

        ui.update_sidebar("sidebar", show=False)

    @output
    @render.data_frame
    def portfolio_table():
        df_disp = filtered.get().copy()
        
        # 將 Date 欄格式化為 YYYY-MM-DD 字串
        if "Date" in df_disp.columns:
            df_disp["Date"] = df_disp["Date"].dt.strftime("%Y-%m-%d")
        
        return df_disp
