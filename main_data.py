"""
Jack Kjar, Shreyas Sao, Ajay Shah
CSE 163
This file contains a script that runs all of our code for cleaning our data
and completing an EDA on the data.
"""
import data_cleaning
import data_analysis
import variable_visualizations


def main() -> None:
    """
    Calls all of our data cleaning, analysis, EDA, and research question
    functions.
    """
    data_cleaning.main()
    data_analysis.main()
    variable_visualizations.main()
    print("Data cleaned and EDA completed!")


if __name__ == "__main__":
    main()
