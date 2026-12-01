"""
Jack Kjar, Shreyas Sao, Ajay Shah
CSE 163
This file contains a script that runs all of our code for the EDA, including
data cleaning, analysis, and visualization.
"""
import data_cleaning
import data_analysis
import variable_visualizations
import question_1
import question_2
import question_3


def main() -> None:
    """
    Calls all of our data cleaning, analysis, EDA, and research question
    functions.
    """
    data_cleaning.main()
    data_analysis.main()
    variable_visualizations.main()
    question_1.main()
    question_2.main()
    question_3.main()
    print("Done!")

if __name__ == "__main__":
    main()
