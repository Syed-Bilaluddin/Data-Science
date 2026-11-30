# Assignment 1 - Data Cleaning Summary

## 1. Dataset Overview

| Metric | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total records | 200 | 200 |
| Total columns | 10 original | 13 including inspection and quality columns |
| Duplicate order IDs | 0 | 0 |
| Records deleted | 0 | 0 |

## 2. Missing Values Comparison

| Column | Before Cleaning | After Cleaning |
|---|---:|---:|
| order_id | 0 | 0 |
| customer_id | 0 | 0 |
| customer_ref | 0 | 0 |
| city | 0 | 0 |
| category | 0 | 0 |
| quantity | 0 detected as blank | 3 |
| unit_price | 1 | 3 |
| order_date | 5 | 5 |
| status | 1 | 1 |
| notes | 156 | 156 |

Note: Before cleaning, the original missing-value count did not include text representations such as `N/A` and `?`. These were converted to missing values during cleaning.

## 3. Cleaning Operations

- Standardized lowercase `karachi` to `Karachi`.
- Converted invalid quantity values (`N/A` and `2o`) to missing.
- Converted question-mark and blank unit prices to missing.
- Converted missing-value representations into proper missing values.
- Converted order dates into datetime format.
- Preserved malformed records and added quality flags.
- Preserved the extra field from order 1121 in an inspection column.
- Retained both customer identifier columns for owner review.
- Preserved all 200 original records.

## 4. Quality Flags

A total of 25 records contain one or more quality flags.

| Flag | Meaning |
|---|---|
| short_row | Original row had fewer fields than expected |
| extra_fields | Original row had additional fields |
| quantity_missing_or_invalid | Quantity is missing or invalid |
| unit_price_missing_or_invalid | Unit price is missing or invalid |
| order_date_missing_or_invalid | Order date is missing or invalid |
| status_missing | Status is missing |
| city_abbreviation_needs_confirmation | City abbreviation requires owner confirmation |

## 5. Automated Testing

Eight automated assertions passed.

- Record count preservation
- Unique order IDs
- Quantity range validation
- Positive unit prices
- Valid category membership
- Customer identifier consistency
- Recognized city values
- Preservation of malformed