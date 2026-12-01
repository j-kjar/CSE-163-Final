'''
Ajay Shah, Jack Kjar, Shreyas Sao
CSE 163
This file contains a script that creates a plot to answer research question 2.
'''
import pandas as pd
import plotly.express as px


def plot_injuries_by_rest(data: pd.DataFrame,
                          file_name: str = 'q2_rest_days.html') -> px.bar:
    '''
    Given a Pandas DataFrame with the injuries and rest days merged, makes a
    bar graph of the average number of injuries per game for each number of
    rest days and saves it as a Plotly figure. Returns a Plotly figure.
    '''
    groups = data.groupby('rest_days')
    group_by_rest = groups['injuries'].agg(['mean', 'count'])
    group_by_rest = group_by_rest.reset_index()

    fig = px.bar(
        group_by_rest,
        x="rest_days",
        y="mean",
        hover_data=["count"],
        labels={
            "rest_days": "Days of rest before game",
            "mean": "Average injuries per game",
            "count": "Number of games",
        },
        title="Injuries per Game by Days of Rest (2012-2025)",
    )

    fig.write_html(file_name)

    return fig


def plot_injuries_by_team(merged: pd.DataFrame,
                          file_name: str = "q2_team_injuries.html") -> px.bar:
    '''
    Given a Pandas DataFrame with the injuries and teams merged, makes a
    bar graph of the average number of injuries per game for each team
    and saves it as a Plotly figure. Returns a Plotly figure.
    '''
    groups = merged.groupby('team')
    group_by_team = groups['injuries'].agg(['mean', 'count'])
    group_by_team = group_by_team.reset_index()

    fig = px.bar(
        group_by_team,
        x="team",
        y="mean",
        hover_data=["count"],
        labels={
            "team": "Team",
            "mean": "Average injuries per game",
            "count": "Number of games",
        },
        title="Injuries per Game by Team (2012-2025)",
    )

    fig.write_html(file_name)

    return fig

def main() -> None:
    data = pd.read_csv("games_and_injuries.csv")
    plot_injuries_by_rest(data)
    plot_injuries_by_team(data)


if __name__ == "__main__":
    main()
