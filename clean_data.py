from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RAW_DATA = BASE_DIR / "dataset.csv"
CLEAN_DATA = BASE_DIR / "cleaned_dataset.csv"
PROFILE_REPORT = BASE_DIR / "data_quality_report.md"


def profile_data(df: pd.DataFrame) -> dict:
    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "missing_values": df.isna().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "numeric_summary": df.describe(include="number").round(2).to_dict(),
    }


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    cleaned["Name"] = cleaned["Name"].str.strip().str.title()
    cleaned["Gender"] = cleaned["Gender"].str.strip().str.title()

    numeric_columns = ["Age", "Salary", "Purchase_Amount"]
    for column in numeric_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
        cleaned[column] = cleaned[column].fillna(cleaned[column].median())

    cleaned["Join_Date"] = pd.to_datetime(cleaned["Join_Date"], errors="coerce")
    cleaned = cleaned.dropna(subset=["Customer_ID", "Name", "Gender", "Join_Date"])
    cleaned = cleaned.drop_duplicates(subset=["Customer_ID"], keep="first")

    cleaned["Tenure_Days"] = (
        pd.Timestamp.today().normalize() - cleaned["Join_Date"]
    ).dt.days
    cleaned["Purchase_to_Salary_Ratio"] = (
        cleaned["Purchase_Amount"] / cleaned["Salary"]
    ).round(4)

    cleaned["Age"] = cleaned["Age"].round(0).astype(int)
    cleaned["Salary"] = cleaned["Salary"].round(2)
    cleaned["Purchase_Amount"] = cleaned["Purchase_Amount"].round(2)
    cleaned["Join_Date"] = cleaned["Join_Date"].dt.strftime("%Y-%m-%d")

    return cleaned.sort_values("Customer_ID").reset_index(drop=True)


def write_profile_report(before: dict, after: dict) -> None:
    lines = [
        "# Data Quality Report",
        "",
        "## Raw Data Profile",
        f"- Rows: {before['row_count']}",
        f"- Columns: {before['column_count']}",
        f"- Duplicate rows: {before['duplicate_rows']}",
        "- Missing values:",
    ]
    lines.extend(f"  - {column}: {count}" for column, count in before["missing_values"].items())
    lines.extend(
        [
            "",
            "## Cleaning Actions",
            "- Standardized `Name` and `Gender` text formatting.",
            "- Converted numeric fields to numeric dtype.",
            "- Filled missing `Age`, `Salary`, and `Purchase_Amount` values with column medians.",
            "- Parsed `Join_Date` into a consistent `YYYY-MM-DD` date format.",
            "- Removed duplicate customer IDs, keeping the first record.",
            "- Engineered `Tenure_Days` and `Purchase_to_Salary_Ratio` for later analysis.",
            "",
            "## Cleaned Data Profile",
            f"- Rows: {after['row_count']}",
            f"- Columns: {after['column_count']}",
            f"- Duplicate rows: {after['duplicate_rows']}",
            "- Missing values:",
        ]
    )
    lines.extend(f"  - {column}: {count}" for column, count in after["missing_values"].items())
    lines.append("")
    PROFILE_REPORT.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    raw_df = pd.read_csv(RAW_DATA)
    before = profile_data(raw_df)
    cleaned_df = clean_data(raw_df)
    after = profile_data(cleaned_df)

    cleaned_df.to_csv(CLEAN_DATA, index=False)
    write_profile_report(before, after)
    print(f"Saved cleaned dataset to {CLEAN_DATA}")
    print(f"Saved quality report to {PROFILE_REPORT}")


if __name__ == "__main__":
    main()
