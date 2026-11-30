# Data Cleaning Decision Log

| No. | Problem | Evidence | Decision | Reason |
|---|---|---|---|---|
| 1 | Inconsistent city names | `Karachi` appears 91 times, `karachi` 10 times, and `KHI` 16 times. | Standardize `karachi` to `Karachi`. Keep `KHI` flagged for confirmation. | Case differences can be safely standardized. Automatically converting `KHI` is rejected until the owner confirms its meaning. |
| 2 | Invalid quantity representation | Orders 1031 and 1088 contain `N/A`. | Convert `N/A` to missing values. | `N/A` is not a valid numeric quantity. Replacing it with an estimated quantity is rejected because the correct value is unknown. |
| 3 | Invalid quantity format | Order 1054 contains `2o`. | Convert it to missing and flag it for review. | The value contains a letter instead of a valid numeric representation. Assuming it means 20 or 2 is rejected. |
| 4 | Unknown unit price | Orders 1023 and 1140 contain `?`. | Convert `?` to missing values. | The actual prices cannot be determined. Guessing prices based on other orders is rejected. |
| 5 | Missing order dates | Five records have blank order dates. | Keep dates missing and flag the affected records. | The correct dates are unavailable. Filling them using nearby dates is rejected. |
| 6 | Missing status | Order 1040 has no status. | Keep the status missing and flag it. | Assuming that the order is completed is rejected because its actual status is unknown. |
| 7 | Short CSV row | Order 1040 contains only seven fields instead of ten. | Preserve the record, fill the three absent trailing fields with missing values, and add a structural warning flag. | Deleting the entire order is rejected because its existing information is still useful. |
| 8 | Extra CSV field | Order 1121 contains an extra value, `unexpected`. | Preserve the extra value in an inspection field and flag the record. | Silently discarding the extra value is rejected because its meaning is unknown. |
| 9 | Redundant customer information | `customer_id` and `customer_ref` match in all 200 records. | Retain both columns and flag the redundancy for owner review. | Removing `customer_ref` is rejected until the owner confirms that it has no separate business purpose. |
| 10 | Missing optional notes | The `notes` column has 156 empty records. | Preserve missing notes without inventing text. | Filling notes with assumed descriptions is rejected because notes may be optional. |
| 11 | Price values need numeric conversion | Two prices contain `?`, and one price is blank. | Convert the price column to numeric values, representing invalid or blank entries as missing. | Keeping mixed text and numeric values is rejected because it prevents reliable numerical analysis. |
| 12 | Date reporting period is unknown | Dates range from 2026-03-01 to 2026-06-29. | Preserve valid dates and ask the owner to confirm the reporting period. | Removing dates based on an assumed reporting period is rejected. |

## Notes

- The original raw CSV file must remain unchanged.
- No records will be deleted during cleaning.
- Unknown values will remain missing rather than being guessed.
- All cleaning decisions will be implemented in Python.
- Records requiring investigation will receive appropriate flags.