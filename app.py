from shiny import App, ui, render
import pandas as pd
import plotly.express as px

# Load the data
df = pd.read_csv('who_tb_data.csv')

# Get unique regions and metrics
regions = sorted(df['g_whoregion'].unique())
# Exclude non-numeric columns and 'year' for metric selection
numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
metrics = [col for col in numeric_cols if col not in ['iso_numeric', 'year']]

app_ui = ui.page_fluid(
    ui.h2("WHO TB Data Visualization"),
    ui.layout_sidebar(
        ui.sidebar(
            ui.input_select("region", "Select Region:", choices=regions),
            ui.input_select("metric", "Select Metric:", choices=metrics, selected="e_pop_num"),
        ),
        ui.output_ui("plotly_plot"),
    ),
)

def server(input, output, session):
    @output
    @render.ui
    def plotly_plot():
        selected_region = input.region()
        selected_metric = input.metric()

        filtered_df = df[df['g_whoregion'] == selected_region]

        fig = px.line(
            filtered_df,
            x="year",
            y=selected_metric,
            color="country",
            hover_name="country",
            title=f"{selected_metric} over Time in {selected_region}"
        )
        return ui.HTML(fig.to_html(full_html=False))

app = App(app_ui, server)
