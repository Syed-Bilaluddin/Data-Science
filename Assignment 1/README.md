# Assignment 1 - Data Detective

## Project Overview

This project investigates and cleans an online shop's order dataset containing 200 records.

The objective is to identify data-quality problems, clean the dataset using Python and Pandas, preserve the original data, and test the cleaned output.

## Project Structure

```text
Assignment 1/
│
├── data/
│   ├── raw/
│   │   └── orders.csv
│   └── processed/
│       └── orders_clean.csv
│
├── profile.py
├── cleanorders.py
├── test_orders.py
├── decision_log.md
├── owner_questions.md
├── summary.md
├── prompt_log.md
└── README.md
```

## Tools Used

- Python
- Pandas
- CSV module
- pathlib
- PowerShell
- Git and GitHub

## How to Run

Run these commands from the Assignment 1 directory.

### 1. Profile the original dataset

```powershell
py profile.py
```

### 2. Clean the dataset

```powershell
py cleanorders.py
```

### 3. Run automated tests

```powershell
py test_orders.py
```

Expected test output:

```text
ALL 8 TESTS PASSED
```

## Data Quality Problems Identified

- Missing values
- Invalid numeric values
- Inconsistent city names
- Malformed CSV rows
- Redundant customer information
- Missing order dates and status

## Cleaning Decisions

Unknown values were not guessed or replaced with estimated values