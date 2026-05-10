# Task 1: Data Immersion and Wrangling

In this task, I prepared the raw customer dataset so it could be used properly in the later analysis tasks. I focused on understanding the columns, checking data quality, cleaning values, and creating a final analysis-ready dataset.

## Files Included

- `dataset.csv`: Original dataset used for the task.
- `clean_data.py`: Python script I wrote to clean the dataset.
- `cleaned_dataset.csv`: Cleaned output file created after running the script.
- `data_cleaning.ipynb`: Notebook version of the cleaning work.
- `data_dictionary.md`: Explanation of each column and its use.
- `data_quality_report.md`: Summary of data issues found and fixed.

## What I Did

- Checked missing values and duplicate records.
- Standardized text fields for consistency.
- Converted date and numeric columns into usable formats.
- Filled missing numeric values using median values.
- Created extra fields such as tenure and spend ratio for analysis.

## How to Run

```bash
python task1/clean_data.py
```

After running the script, the cleaned file is saved as `cleaned_dataset.csv`.
