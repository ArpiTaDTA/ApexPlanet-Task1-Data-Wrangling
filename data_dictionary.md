# Data Dictionary

| Column | Type | Meaning | Business Relevance |
| --- | --- | --- | --- |
| Customer_ID | Integer | Unique identifier for each customer. | Supports customer-level analysis and duplicate detection. |
| Name | Text | Customer name. | Useful for record review and stakeholder-friendly examples. |
| Age | Integer | Customer age in years. | Enables demographic segmentation and purchase behavior comparison. |
| Gender | Text | Customer gender category. | Supports high-level segment comparison. |
| Salary | Decimal | Customer salary amount. | Helps estimate purchasing power and value segments. |
| Purchase_Amount | Decimal | Amount spent by the customer. | Core revenue/value metric for analysis. |
| Join_Date | Date | Date the customer joined. | Enables tenure, cohort, and retention-style analysis. |
| Tenure_Days | Integer | Days between join date and the current run date. | Measures customer maturity and relationship length. |
| Purchase_to_Salary_Ratio | Decimal | Purchase amount divided by salary. | Normalizes spend relative to customer salary. |

## Notes

- Missing numeric values are imputed with medians to reduce the influence of outliers.
- `Join_Date` is standardized to `YYYY-MM-DD`.
- Customer IDs are treated as the primary key.
