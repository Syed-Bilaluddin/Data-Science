# Data Cleaning Decision Log

| No. | Problem | Evidence | Decision | Reason |
|---|---|---|---|---|
| 1 | Inconsistent cities | Karachi, karachi, KHI | Standardize karachi; flag KHI. | Case can be corrected safely, but KHI needs confirmation. |
| 2 | Missing quantities | Two N/A values | Convert to missing. | Actual quantities are unknown. |
| 3 | Invalid quantity | Order 1054 has 2o | Convert to missing and flag. | Cannot assume it means 20 or 2. |
| 4 | Unknown prices | Two ? values and one blank | Convert to missing. | Actual prices cannot be determined. |
| 5 | Missing dates | Five blank dates | Keep missing and flag. | Dates cannot be guessed. |
| 6 | Missing status | Order 1040 has no status | Keep missing and flag. | Cannot assume the order is completed. |
| 7 | Short row | Line 41 has seven fields. | Preserve and flag the row. | Existing information is still useful. |
| 8 | Extra field | Line 122 contains unexpected. | Preserve extra value and flag. | Its meaning is unknown. |
| 9 | Redundant columns | customer_id and customer_ref match. | Keep both columns for review. | Owner must confirm whether both are needed. |
| 10 | Missing notes | 156 missing values | Leave missing. | Notes may be optional; inventing text is inappropriate. |

## Notes
- Original CSV remains unchanged.
- No records are deleted.
- Unknown values remain missing.
- All cleaning is performed through Python.
- Unusual records are flagged for review.
