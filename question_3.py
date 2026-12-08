"""
Shreyas Sao, Jack Kjar, Ajay Shah
CSE 163 A
Find the NFL positions with the most and fewest injuries.
"""

import pandas as pd
import plotly.express as px


def count_injuries(injuries: pd.DataFrame) -> pd.Series:
    """
    Behavior:
        Counts the number of reported out designations for each position.
        Rows with a blank or missing position are ignored.
    Parameters:
        injuries - DataFrame of injury reports with a "position" column
    Returns:
        Series - the number of injuries counts from most to least
    Exceptions:
        None
    """
    injuries = injuries[injuries["report_status"] == "Out"]
    has_position = injuries["position"].str.strip() != ""
    valid = injuries[has_position]
    return valid["position"].value_counts()


def plot_injuries(counts: pd.Series) -> px.bar:
    """
    Behavior:
    Creates a bar chart of the number of reported injuries for each position.
    Parameters:
        counts: number of injuries for each position, indexed by
                position
    Returns:
    px.bar - bar chart of the number of reported injuries for each position.
    """
    return px.bar(
        x=counts.index,
        y=counts.values,
        title="Reported NFL Injuries by NFL Position 2012 -2025",
        labels={"x": "Position", "y": "Number of Injuries"},
        color_discrete_sequence=["#32006e"]
    )


def main() -> None:
    injuries = pd.read_csv("cleaned_injuries.csv")
    counts = count_injuries(injuries)

    fig = plot_injuries(counts)
    fig.write_html("q3_injuries_by_position.html")


if __name__ == "__main__":
    main()
