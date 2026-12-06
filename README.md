# Analyzing the Factors Behind Movie Success

By Saya Mehta and Camelee Yee

## About the Project

For our CSE 163 final project, we looked at whether a movie's budget,
lead actor's past movies, release month or year, and runtime are related
to how much money it makes at the worldwide box office. We also trained a
few models to see how well these factors can predict revenue. Our
challenge goals are Messy Data and Machine Learning.

## Datasets

We used The Movies Dataset by Rounak Banik on Kaggle:
https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset

You need a free Kaggle account to download it. The download has several
CSV files, but our code only uses these two:

- `movies_metadata.csv`
- `credits.csv`

Put both files in the main project folder, next to the Python files. The
code won't find them anywhere else, including the `data/` folder. They
aren't in this repository because `credits.csv` is too large for GitHub.

## Requirements

We used Python 3.13 and these libraries:

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

Install them with:

```
python -m pip install pandas numpy matplotlib seaborn scikit-learn
```

All the commands in this README use `python`. If that doesn't work on
your computer, try `python3` instead.

## Files

Analysis:

- `movie_eda.py`: Cleans the budget, revenue, runtime, and release date
  data and prints counts and summary statistics. Makes a budget vs.
  revenue scatter plot and a bar chart of average revenue by release
  month.
- `eda.py`: Makes four graphs from the cleaned data: budget vs. revenue,
  runtime vs. revenue, median revenue by release season, and revenue for
  the five most common genres.
- `runtime_vs_revenue.py`: Prints revenue and runtime statistics and
  makes a runtime vs. revenue scatter plot.
- `release_year_vs_revenue.py`: Makes a line graph of median revenue by
  release year.
- `cast_analysis.py`: Finds each movie's lead actor from `credits.csv`
  and the average revenue of that actor's earlier lead roles. Prints the
  correlation between past and current revenue and makes a scatter plot.
- `machine_learning.py`: Trains a median baseline, linear regression, and
  a decision tree to predict revenue from budget, runtime, release month,
  release year, and the lead actor's past revenue. The models train on
  the oldest 80% of movies and are tested on the newest 20%. Prints the
  mean absolute error and R-squared for each model and makes a feature
  importance chart.

Tests:

- `movie_eda_test.py`: Tests `get_month` in `movie_eda.py`.
- `runtime_vs_revenue_test.py`: Checks that the data loaded by
  `runtime_vs_revenue.py` has no missing or zero runtimes or revenues.
- `release_year_vs_revenue_test.py`: Runs the release year graph function
  on a small made-up dataset.
- `cast_analysis_test.py`: Tests that `cast_analysis.py` picks the right
  lead actor and calculates past revenue correctly, including movies
  released on the same day.
- `machine_learning_test.py`: Checks that the data prepared for the
  models has no missing or invalid values, and that the decision tree
  trains correctly on a small made-up dataset.

Other:

- `graphs/`: Saved copies of our graphs.

## How to Run

1. Download this repository. Click the green Code button on GitHub and
   choose Download ZIP, or run:

   ```
   git clone https://github.com/sayamehta05/CSE-163-Project---Factors-that-contribute-to-movie-success.git
   ```

2. Download the dataset from Kaggle and put `movies_metadata.csv` and
   `credits.csv` in the main project folder.

3. Install the libraries:

   ```
   python -m pip install pandas numpy matplotlib seaborn scikit-learn
   ```

4. Open a terminal in the main project folder and run each file:

   ```
   python movie_eda.py
   python eda.py
   python runtime_vs_revenue.py
   python release_year_vs_revenue.py
   python cast_analysis.py
   python machine_learning.py
   ```

`eda.py`, `runtime_vs_revenue.py`, and `release_year_vs_revenue.py` open
each graph in a window. Close the window to keep the script going.
`eda.py` opens four windows, one at a time.

`cast_analysis.py` and `machine_learning.py` take longer because
`credits.csv` is large.

## Testing

Make sure the CSV files are in the main project folder, then run:

```
python movie_eda_test.py
python runtime_vs_revenue_test.py
python release_year_vs_revenue_test.py
python cast_analysis_test.py
python machine_learning_test.py
```

Each file prints a message when its tests pass. If a test fails, Python
shows an `AssertionError`.

`runtime_vs_revenue_test.py` needs `movies_metadata.csv`, and
`machine_learning_test.py` needs both CSV files. The other three don't
use the dataset. `release_year_vs_revenue_test.py` opens a graph window,
so close it to finish the test. `machine_learning_test.py` also prints
the model scores for its small test dataset.

## Outputs

Each script saves its graphs as PNG files in the main project folder.

- `movie_eda.py`: `budget_vs_revenue.png`, `release_date_vs_revenue.png`
- `eda.py`: `budget_revenue.png`, `runtime_revenue.png`,
  `season_revenue.png`, `genre_revenue.png`
- `runtime_vs_revenue.py`: `runtime_revenue.png`
- `release_year_vs_revenue.py`: `release_date_revenue.png`
- `cast_analysis.py`: `cast_revenue.png`
- `machine_learning.py`: `feature_importance.png`

`eda.py` and `runtime_vs_revenue.py` both save `runtime_revenue.png`, so
whichever one you run last replaces the other's file.

The scripts also print statistics in the terminal, and
`machine_learning.py` prints each model's mean absolute error and
R-squared.
