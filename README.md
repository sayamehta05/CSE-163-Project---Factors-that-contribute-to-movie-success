# Analyzing the Factors Behind Movie Success

By Saya Mehta and Camelee Yee

## About the Project

For our CSE 163 final project, we looked at how different movie
characteristics relate to worldwide box office revenue. We wanted to see
if things like budget, runtime, release date, and the lead actor's past
movies can help explain or predict how much money a movie makes.

Our research questions are:

1. Production budget: Do movies with bigger budgets earn more revenue?
2. Cast experience: Do movies with a lead actor who had successful
   earlier movies earn more revenue?
3. Release timing: Do movies released in certain months or years earn
   more revenue?
4. Runtime: Is there a relationship between a movie's length and its
   revenue?

We used pandas to clean the data and seaborn and matplotlib to make
graphs. We also trained three models to predict revenue: a baseline that
always guesses the median revenue, linear regression, and a decision
tree. We compared them using mean absolute error and R-squared, and
looked at which features mattered most in the decision tree.

Our challenge goals are Messy Data and Machine Learning. For Messy Data,
a lot of movies in the dataset have missing values or a budget or revenue
of 0, so we had to filter those out before doing any analysis. For
Machine Learning, we built the three prediction models described above.

Keep in mind that these are patterns in past data. They don't prove that
any one factor causes a movie to make more money.

## Datasets

We used The Movies Dataset by Rounak Banik on Kaggle. The data
originally comes from The Movie Database (TMDB).

Download link:
https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset

You need a free Kaggle account to download it. The download comes with
several CSV files, but our code only uses two of them:

- `movies_metadata.csv`
- `credits.csv`

Put both files in the main project folder, in the same place as the
Python files. Our code won't find them if they are in a different folder.
The CSV files are not included in this repository because `credits.csv`
is too large to upload to GitHub.

## Requirements

We used Python 3.13. You also need these libraries:

- pandas
- matplotlib
- seaborn
- scikit-learn

You can install them with:

```
pip install pandas matplotlib seaborn scikit-learn
```

## Files

- `movie_eda.py`: Cleans the budget, revenue, runtime, and release date
  data and prints summary statistics. Makes a scatter plot of budget vs.
  revenue and a bar chart of average revenue by release month.
- `runtime_vs_revenue.py`: Compares runtime and revenue. Prints summary
  statistics and makes a scatter plot of runtime vs. revenue.
- `release_year_vs_revenue.py`: Makes a line graph of median revenue for
  each release year.
- `cast_analysis.py`: Uses `credits.csv` to find the lead actor of each
  movie and the average revenue of that actor's earlier movies. Prints
  the correlation between past and current revenue and makes a scatter
  plot comparing them.
- `machine_learning.py`: Trains the baseline, linear regression, and
  decision tree models to predict revenue. It uses budget, runtime,
  release month, release year, and the lead actor's past revenue. The
  models are trained on the oldest 80% of movies and tested on the newest
  20%. Prints the mean absolute error and R-squared for each model and
  makes a feature importance chart for the decision tree. This file uses
  functions from `cast_analysis.py`.
- `movie_eda_test.py`: Tests the `get_month` function in `movie_eda.py`.
- `runtime_vs_revenue_test.py`: Tests that the cleaned data in
  `runtime_vs_revenue.py` has no missing or zero runtimes or revenues.
- `release_year_vs_revenue_test.py`: Tests the release year graph
  function in `release_year_vs_revenue.py` on a small sample of data.
- `graphs/`: Saved copies of the graphs our code makes.

## How to Run

1. Download this repository. You can click the green Code button on
   GitHub and choose Download ZIP, or run:

   ```
   git clone https://github.com/sayamehta05/CSE-163-Project---Factors-that-contribute-to-movie-success.git
   ```

2. Download the dataset from the Kaggle link above and put
   `movies_metadata.csv` and `credits.csv` in the main project folder.
3. Install the libraries listed under Requirements.
4. Open a terminal in the main project folder and run each script:

   ```
   python movie_eda.py
   python runtime_vs_revenue.py
   python release_year_vs_revenue.py
   python cast_analysis.py
   python machine_learning.py
   ```

`runtime_vs_revenue.py` and `release_year_vs_revenue.py` open the graph
in a new window. Close the window to let the script finish.

`cast_analysis.py` and `machine_learning.py` take longer to run because
`credits.csv` is a large file.

## Testing

From the main project folder, run:

```
python movie_eda_test.py
python runtime_vs_revenue_test.py
python release_year_vs_revenue_test.py
```

Each file prints a message when its tests pass. If a test fails, Python
shows an `AssertionError`.

`runtime_vs_revenue_test.py` loads `movies_metadata.csv`, so the dataset
needs to be in the main project folder first. The other two test files
don't need the dataset. `release_year_vs_revenue_test.py` also opens a
graph window, so close it to finish the test.

## Outputs

Each script saves its graphs as PNG files in the folder you run it from.
Copies of our graphs are in the `graphs/` folder.

- `movie_eda.py`: `budget_vs_revenue.png` and
  `release_date_vs_revenue.png`
- `runtime_vs_revenue.py`: `runtime_revenue.png`
- `release_year_vs_revenue.py`: `release_date_revenue.png`
- `cast_analysis.py`: `cast_revenue.png`
- `machine_learning.py`: `feature_importance.png`, plus the mean absolute
  error and R-squared for each model printed in the terminal

The scripts also print summary statistics in the terminal, like row
counts, averages, and correlations.
