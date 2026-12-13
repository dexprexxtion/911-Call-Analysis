"""Pandas data functions and Matplotlib charts for the 911 Call Analysis app."""

# Import the tools used to read, organize, and chart the incident data.
from pathlib import Path
import random

import pandas as pd
import matplotlib.pyplot as plt


# Keep the CSV beside this Python file, in the project's data folder.
DATA_FILE = Path(__file__).parent / "data" / "911_calls.csv"
CHART_COUNT = 4
SERVICES = ["Police", "Medical", "Fire"]
TIME_PERIODS = ["Night", "Morning", "Afternoon", "Evening"]


# Read the incident CSV file into a pandas DataFrame.
def load_calls():
    return pd.read_csv(DATA_FILE)


# Get the location names from the data for the app's location list.
def get_locations(calls):
    return sorted(calls["Location"].unique().tolist())


# Return the incident rows for one location to display in the table.
def get_incident_rows(calls, location):
    location_calls = calls[calls["Location"] == location]
    return list(location_calls.itertuples(index=False, name=None))


# Return the CSV column names for the table headings.
def get_column_names(calls):
    return calls.columns.tolist()


# Return the number of records to display in the app's status line.
def get_call_count(calls):
    return len(calls)


# Set chart text sizes and create the empty figure used by the app.
def create_figure():
    plt.rcParams.update(
        {
            "font.size": 11,
            "axes.titlesize": 15,
            "axes.labelsize": 12,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
        }
    )
    figure = plt.figure(figsize=(7, 5))
    plt.text(0.5, 0.5, "Your chart will appear here", ha="center", va="center")
    plt.axis("off")
    return figure


# Draw the requested chart in a figure and return its heading for the app.
def draw_chart(figure, calls, location, chart_number):
    location_calls = calls[calls["Location"] == location].copy()
    location_calls["Hour"] = pd.to_datetime(
        location_calls["Call_Time"], format="%H:%M"
    ).dt.hour
    plt.figure(figure.number)
    plt.clf()

    if chart_number == 0:
        # Count call types, shuffle their order, and draw a bar chart.
        counts = location_calls["Call_Type"].value_counts()
        call_types = list(counts.index)
        random.shuffle(call_types)
        plt.bar(call_types, counts.reindex(call_types).values, color="steelblue")
        plt.title("Calls by Type in " + location)
        plt.xlabel("Type of incident")
        plt.ylabel("Number of calls")
        plt.xticks(rotation=25, ha="right")
    elif chart_number == 1:
        # Count the incidents in each hour and draw a line chart.
        counts = (
            location_calls["Hour"]
            .value_counts()
            .reindex(range(24), fill_value=0)
            .sort_index()
        )
        plt.plot(counts.index, counts.values, marker="o", color="darkorange")
        plt.title("Calls by Hour in " + location)
        plt.xlabel("Hour of day")
        plt.ylabel("Number of calls")
        plt.xticks(range(0, 24, 2))
        plt.xlim(0, 23)
        plt.grid(True, alpha=0.3)
    elif chart_number == 2:
        # Count each service by hour and draw one line for each service.
        service_counts = location_calls.groupby(
            ["Hour", "Service_Dispatched"]
        ).size().unstack(fill_value=0)
        service_counts = service_counts.reindex(range(24), fill_value=0)
        service_counts = service_counts.reindex(columns=SERVICES, fill_value=0)
        service_counts.plot(ax=plt.gca(), marker="o")
        plt.title("Services Dispatched by Hour in " + location)
        plt.xlabel("Hour of day")
        plt.ylabel("Number of dispatches")
        plt.xticks(range(0, 24, 2))
        plt.xlim(0, 23)
        plt.grid(True, alpha=0.3)
        plt.legend(title="Service")
    else:
        # Group service counts into four parts of the day and draw grouped bars.
        location_calls["Time_Period"] = pd.cut(
            location_calls["Hour"],
            bins=[-1, 5, 11, 17, 23],
            labels=TIME_PERIODS,
        )
        grouped_counts = location_calls.groupby(
            ["Time_Period", "Service_Dispatched"], observed=False
        ).size().unstack(fill_value=0)
        grouped_counts = grouped_counts.reindex(index=TIME_PERIODS, fill_value=0)
        grouped_counts = grouped_counts.reindex(columns=SERVICES, fill_value=0)
        grouped_counts.plot(kind="bar", ax=plt.gca())
        plt.title("Service Dispatches by Time Period in " + location)
        plt.xlabel("Time period")
        plt.ylabel("Number of dispatches")
        plt.xticks(rotation=0)
        plt.legend(title="Service")

    # Fit the chart into the figure and give the app its chart heading.
    plt.tight_layout()
    return f"Chart {chart_number + 1} of {CHART_COUNT} - {location}"


# Run the charts separately from Tkinter when this file is started directly.
def main():
    calls = load_calls()
    locations = get_locations(calls)

    print("911 Call Analysis - standalone charts")
    for number, location in enumerate(locations, start=1):
        print(f"{number}. {location}")

    choice = input("Choose a location number: ")
    if not choice.isdigit() or not 1 <= int(choice) <= len(locations):
        print("Please run the program again and enter a number from the list.")
        return

    location = locations[int(choice) - 1]
    chart_folder = Path(__file__).parent / "charts"
    chart_folder.mkdir(exist_ok=True)

    # Save all four charts as image files without opening the Tkinter app.
    for chart_number in range(CHART_COUNT):
        figure = create_figure()
        draw_chart(figure, calls, location, chart_number)
        file_name = f"{location.lower().replace(' ', '_')}_chart_{chart_number + 1}.png"
        figure.savefig(chart_folder / file_name)
        plt.close(figure)

    print(f"Four charts for {location} were saved in the charts folder.")


# Start standalone mode only when func.py is run directly.
if __name__ == "__main__":
    main()
