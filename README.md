# CSE-163-Final

**Group Members:** Ajay Shah, Jack Kjar, Shreyas Sao

## Necessary Downloads

To run our project, ensure you have downloaded python, and installed the pandas and plotly libraries. No other external downloads should be necessary (except for the actual project repo including all of our datasets and python scripts).

## File descriptions

- **`data_cleaning.py`:** This file reads in all of the .csv data and cleans/merges the datasets to produce the necessary files for our analysis.
- **`data_analysis.py`:** This file uses the cleaned data and prints out necessary information for our project EDA, such as the shape of each dataset and number of missing entries.
- **`variable_visualizations.py`:** This file produces all of the visualizations used in our project EDA.
- **`question_1.py`:** This file produces the figure used to answer research question 1.
- **`question_2.py`:** This file produces the figure used to answer research question 2.
- **`question_3.py`:** This file produces the figure used to answer research question 3.
- **`test_data_analysis.py`:** This file tests our data_analysis.py file.
- **`test_data_cleaning.py`:** This file tests our data_cleaning.py file.
- **`main_data.py`:** This file runs all of the code necessary to clean/merge our data and perform an EDA on that data.
- **`main_questions.py`:** This file runs all of the code necessary to generate the figures used to answer our research questions.
- **`main_tests.py`:** This file runs all of our testing code, ensuring that our data cleaning and data analysis has no bugs.
- **`cleaned_injuries.csv`:** This file contains the merged and cleaned data from all the injuries_<year>.csv files that is necessary for our analysis.
- **`games_and_injuries.csv`:** This file contains the data from cleaned_injuries.csv merged with data from games.csv. It is used to answer our second research question about rest days and injuries.
- **`injuries_<year>.csv`:** These are all of the files downloaded from our dataset containing injury data. Each file has one year of injury data, and there are files for the years from 2012 to 2025.
- **`games.csv`:** This file contains data from every NFL game between 2012 and 2025. We downloaded it from the dataset linked in our report. It is used in our merge operation to produce `games_and_injuries.csv`, which is in turn used to answer our second research question.
- **`/test_data`**: This directory contains all the data files we created to test our code.
- **`q1_injuries_over_time.html`**: This file contains the html code for our graph showing the number of "out" designations for each year in the NFL between 2012 and 2025. Used in answering question 1.
- **`q2_rest_days.html`**: This file contains the html code for our graph showing the number of "out" designations for each amount of rest days in the NFL between 2012 and 2025. Used in answering question 2.
- **`q13_injuries_by_position.html`**: This file contains the html code for our graph showing the number of "out" designations for each position group in the NFL between 2012 and 2025. Used in answering question 3.



## How to run our project

1. Download all the files in our repo and do not change the location of any files.
2. Ensure python is installed.
3. Open a terminal, and install pandas and plotly using the following commands: `pip install pandas`, `pip install plotly`.
4. Navigate to the directory where our project is downloaded, open the terminal, and run `main_data.py` by typing the following into your terminal: `python main_data.py`
5. Allow this to run until you see "Data cleaned and EDA completed!" printed onto the terminal. At this point, our data has been cleaned and an EDA has been performed on it.
6. Run `main_questions.py` by typing the following into the same terminal from above: `python main_questions.py`
7. Allow this to run until you see "Questions answered!" printed onto the terminal. At this point, all of the visualizations necessary to answer our research questions have been created.
8. If you wish to run our tests, type the following command into the same terminal as mentioned above: `python main_tests.py`. Allow this to run until you see "All tests passed!" printed onto the terminal twice. At this point, our code has been tested.

## Visualization Naming Scheme

Our visualizations for the EDA adhere to the following naming scheme: Any graph file starting with "injuries" is part of our EDA on "cleaned_injuries.csv", any graph file starting with "merged" is part of our EDA on "games_and_injuries.csv". Our research question graph files are labeled according to which question they answer and the type of data displayed in them.

## External Library Challenge Goal

Our group specifically chose to use Plotly to create our figures as the graphs they create are interactive. That means that downloading and locally hosting the .html files is highly encouraged, as this will allow you to better inspect our data and the conclusions we drew from it.
