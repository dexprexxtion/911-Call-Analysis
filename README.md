# 911 Call Analysis

A simple Class 12 project dashboard built with Python and Tkinter. It loads a
fictional dataset of 700 911-call incidents from `data/911_calls.csv` into a
pandas DataFrame. Each incident has a date, location, call type, call time, and
one dispatched service. Select a location in the sidebar and click **Analyze**
to view charts for call type, incidents by hour, and dispatched services by
hour. Use **Previous** and **Next** to switch between the three charts, or
**View Incident Table** to open a scrollable table for the selected location.
Each chart is also saved as a PNG file in the project folder.

## Run the app

1. Install Python 3.9 or newer.
2. Install pandas with `python -m pip install -r requirements.txt`.
3. Start the dashboard with `python app.py`.

The pandas and Matplotlib code is kept separately in `func.py` and is used by
the Tkinter app in `app.py`. The CSV is loaded there into a pandas DataFrame
named `df`.

In the code, `df` is just a normal variable name for the table of CSV data.
It is not a special Python keyword.

Tkinter is included with most standard Python installations. If it is missing,
install the Tk support package provided for your Python distribution.

Resize or maximize the window as needed. The sample records are fictional and
the location-specific time patterns are illustrative, not real emergency
statistics.
