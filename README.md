# Custom CSV Parser

## Overview
This project implements a robust CSV (Comma-Separated Values) reader and writer from scratch in Python. It demonstrates a deep understanding of data serialization, file I/O, and state management. The implementation handles complex edge cases such as:
* Fields containing commas.
* Fields enclosed in double quotes.
* Embedded newlines within quoted fields.
* Escaped double quotes (e.g., `""` inside a field).

## Project Structure
* `custom_csv.py`: Contains the `CustomCsvReader` and `CustomCsvWriter` classes.
* `benchmark.py`: A script to generate synthetic data and measure performance against Python's standard `csv` library.
* `test_writer.py` / `test_reader.py`: Simple usage examples.

## Setup
1. Clone the repository or download the source code.
2. Ensure you have Python installed (3.6+ recommended).
3. Navigate to the project directory:
   ```bash
   cd csv-parser-project