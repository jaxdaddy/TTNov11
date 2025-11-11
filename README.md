# WHO TB Data Shiny Application

This is a Shiny application designed to visualize World Health Organization (WHO) Tuberculosis (TB) data. Users can select a global region and a specific metric to see how different countries within that region have performed over time.

## Features

*   **Region Selection:** Choose from various WHO global regions.
*   **Metric Selection:** Select different TB-related metrics (e.g., incidence rates, mortality rates).
*   **Time-Series Plot:** Visualize the selected metric for all countries within the chosen region over the years.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

To run the Shiny application, execute the following command in your terminal:

```bash
shiny run app.py
```

Then, open your web browser and navigate to the address provided in the terminal (usually `http://127.0.0.1:8000`).

## Data Source

The data used in this application is sourced from the WHO TB Burden Data, accessed via the `getTBinR` package. More details can be found in `meta.yaml`.

## Project Structure

*   `app.py`: The main Shiny application script.
*   `who_tb_data.csv`: The dataset containing the WHO TB burden data.
*   `meta.yaml`: Metadata about the dataset.
*   `requirements.txt`: Lists the Python dependencies required to run the application.
*   `README.md`: This file.
*   `ttpd.py`: A script used to download the data for this challenge.
*   `who_tb_map.png`: A world map visualizing the estimated TB incidence rates.
