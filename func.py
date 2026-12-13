"""Pandas and Matplotlib code used by the Tkinter app."""

# Import pandas to read the CSV and pyplot to create charts.
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Read the CSV into a pandas DataFrame called df.
data_file = Path(__file__).parent / "data" / "911_calls.csv"
df = pd.read_csv(data_file)
 

# Return the location names to show in the app.
def get_locations():
    return sorted(df["Location"].unique())


# Return the CSV headings for the app's incident table.
def get_columns():
    return list(df.columns)


# Return only the incident rows for the selected location.
def get_rows(location):
    location_data = df[df["Location"] == location]
    return location_data.values.tolist()


# Create the empty chart shown when the app first opens.
def create_figure():
    plt.rcParams["font.size"] = 11
    figure = plt.figure(figsize=(7, 5))
    plt.text(0.5, 0.5, "Your chart will appear here", ha="center", va="center")
    plt.axis("off")
    return figure


# Make and save a bar chart showing the call types for one location.
def chart_1(figure, location):
    location_data = df[df["Location"] == location]
    call_counts = location_data["Call_Type"].value_counts()

    plt.figure(figure.number)
    plt.clf()
    plt.bar(call_counts.index, call_counts.values)
    plt.title("Calls by Type in " + location)
    plt.xlabel("Type of incident")
    plt.ylabel("Number of calls")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    file_name = location.replace(" ", "_") + "_chart_1.png"
    plt.savefig(Path(__file__).parent / file_name)


# Make and save a line chart showing the number of calls in each hour.
def chart_2(figure, location):
    location_data = df[df["Location"] == location]
    call_hours = pd.to_datetime(
        location_data["Call_Time"], format="%H:%M"
    ).dt.hour
    hourly_counts = call_hours.value_counts().sort_index()

    plt.figure(figure.number)
    plt.clf()
    plt.plot(hourly_counts.index, hourly_counts.values, marker="o")
    plt.title("Calls by Hour in " + location)
    plt.xlabel("Hour of day")
    plt.ylabel("Number of calls")
    plt.grid(True)
    plt.tight_layout()
    file_name = location.replace(" ", "_") + "_chart_2.png"
    plt.savefig(Path(__file__).parent / file_name)


# Make and save a line chart showing services dispatched in each hour.
def chart_3(figure, location):
    location_data = df[df["Location"] == location]
    police_calls = location_data[
        location_data["Service_Dispatched"] == "Police"
    ]
    medical_calls = location_data[
        location_data["Service_Dispatched"] == "Medical"
    ]
    fire_calls = location_data[location_data["Service_Dispatched"] == "Fire"]

    police_hours = pd.to_datetime(
        police_calls["Call_Time"], format="%H:%M"
    ).dt.hour.value_counts().sort_index()
    medical_hours = pd.to_datetime(
        medical_calls["Call_Time"], format="%H:%M"
    ).dt.hour.value_counts().sort_index()
    fire_hours = pd.to_datetime(
        fire_calls["Call_Time"], format="%H:%M"
    ).dt.hour.value_counts().sort_index()

    plt.figure(figure.number)
    plt.clf()
    plt.plot(police_hours.index, police_hours.values, marker="o", label="Police")
    plt.plot(medical_hours.index, medical_hours.values, marker="o", label="Medical")
    plt.plot(fire_hours.index, fire_hours.values, marker="o", label="Fire")
    plt.title("Services Dispatched by Hour in " + location)
    plt.xlabel("Hour of day")
    plt.ylabel("Number of dispatches")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    file_name = location.replace(" ", "_") + "_chart_3.png"
    plt.savefig(Path(__file__).parent / file_name)
