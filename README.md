# ETL CSV to SQLite

This project implements a simple ETL (Extract, Transform, Load) pipeline using Python. It reads data from a CSV file, performs basic data cleaning, and loads the result into a SQLite database.

## Project Structure

- [`main.py`](main.py): The main script that executes the ETL process.
- [`covid_19_clean_complete.csv`](covid_19_clean_complete.csv): The source dataset (COVID-19 data).
- `simple_etl.db`: The output SQLite database (generated after running the script).

## Prerequisites

- Python 3.x
- pandas

You can install the required library using pip:

```sh
pip install pandas
```

## Usage

Run the main script to execute the ETL pipeline:

```sh
python main.py
```

## Process Overview

1.  **Extract**: Reads the [`covid_19_clean_complete.csv`](covid_19_clean_complete.csv) file into a pandas DataFrame.
2.  **Transform**: Checks for an "id" column and drops rows with missing values in that column.
3.  **Load**: Writes the cleaned data to a SQLite database file named `simple_// filepath: c:\Users\Abhinav Sagar\Documents\etl-csv-to-sqlite\README.md
# ETL CSV to SQLite

This project implements a simple ETL (Extract, Transform, Load) pipeline using Python. It reads data from a CSV file, performs basic data cleaning, and loads the result into a SQLite database.

## Project Structure

- [`main.py`](main.py): The main script that executes the ETL process.
- [`covid_19_clean_complete.csv`](covid_19_clean_complete.csv): The source dataset (COVID-19 data).
- `simple_etl.db`: The output SQLite database (generated after running the script).

## Prerequisites

- Python 3.x
- pandas

You can install the required library using pip:

```sh
pip install pandas
```

## Usage

Run the main script to execute the ETL pipeline:

```sh
python main.py
```

## Process Overview

1.  **Extract**: Reads the [`covid_19_clean_complete.csv`](covid_19_clean_complete.csv)