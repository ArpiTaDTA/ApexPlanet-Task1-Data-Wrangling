# Data Quality Report

## Raw Data Profile
- Rows: 10
- Columns: 7
- Duplicate rows: 0
- Missing values:
  - Customer_ID: 0
  - Name: 0
  - Age: 1
  - Gender: 0
  - Salary: 1
  - Purchase_Amount: 1
  - Join_Date: 0

## Cleaning Actions
- Standardized `Name` and `Gender` text formatting.
- Converted numeric fields to numeric dtype.
- Filled missing `Age`, `Salary`, and `Purchase_Amount` values with column medians.
- Parsed `Join_Date` into a consistent `YYYY-MM-DD` date format.
- Removed duplicate customer IDs, keeping the first record.
- Engineered `Tenure_Days` and `Purchase_to_Salary_Ratio` for later analysis.

## Cleaned Data Profile
- Rows: 10
- Columns: 9
- Duplicate rows: 0
- Missing values:
  - Customer_ID: 0
  - Name: 0
  - Age: 0
  - Gender: 0
  - Salary: 0
  - Purchase_Amount: 0
  - Join_Date: 0
  - Tenure_Days: 0
  - Purchase_to_Salary_Ratio: 0
