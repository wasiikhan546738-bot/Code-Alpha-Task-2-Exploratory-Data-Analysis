# CodeAlpha Task 2 — Exploratory Data Analysis (EDA)

## Objective
Ask meaningful questions, inspect dataset structure and data types, identify patterns and potential anomalies, validate assumptions with statistics, and check data quality.

## Dataset
The included `Data/sample_books_dataset.csv` is a clearly labelled practice sample. To analyse the exact dataset from your completed Task 1, copy `CodeAlpha_Web_Scraping_Dataset.csv` into the `Data` folder. The script automatically prioritizes that real Task 1 file when present.

## Run in VS Code
```bash
py -m pip install pandas matplotlib
py eda_analysis.py
```

## Outputs
`Outputs/EDA_Summary.txt` contains the main data-quality checks and descriptive statistics. The terminal displays shape, columns, data types, missing values, duplicates, descriptive statistics, rating counts, and potential numeric outliers.

## Important
Do not submit the sample dataset as if it were the scraped Task 1 dataset. Replace/use the actual Task 1 CSV before final submission.
