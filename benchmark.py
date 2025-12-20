import timeit
import csv
import random
import string
import os
from custom_csv import CustomCsvReader, CustomCsvWriter

# --- CONFIGURATION ---
ROWS = 10000        # Number of rows to generate
COLS = 5            # Columns per row
FILENAME = "benchmark_test.csv"
LOOPS = 5           # How many times to repeat the test for accuracy

def generate_data():
    """Generates a random dataset with edge cases (quotes, commas, newlines)."""
    print(f"Generating random dataset with {ROWS} rows...")
    data = []
    for _ in range(ROWS):
        row = []
        for _ in range(COLS):
            # Generate random string including delimiters to test quoting logic
            chars = string.ascii_letters + " " + "," + "\"" + "\n"
            field = ''.join(random.choices(chars, k=15))
            row.append(field)
        data.append(row)
    return data

# Generate data once to use for both tests
dataset = generate_data()

# --- WRITER TESTS ---
def test_custom_writer():
    with open(FILENAME, 'w', encoding='utf-8') as f:
        writer = CustomCsvWriter(f)
        writer.writerows(dataset)

def test_std_writer():
    with open(FILENAME, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(dataset)

# --- READER TESTS ---
def test_custom_reader():
    with open(FILENAME, 'r', encoding='utf-8') as f:
        reader = CustomCsvReader(f)
        for row in reader:
            pass # Just consume the data

def test_std_reader():
    with open(FILENAME, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            pass

# --- RUNNING THE BENCHMARK ---
if __name__ == "__main__":
    print(f"\nRunning Benchmark ({LOOPS} loops per test)...")
    print("-" * 50)

    # Measure Write Speed
    t_cust_w = timeit.timeit(test_custom_writer, number=LOOPS)
    t_std_w = timeit.timeit(test_std_writer, number=LOOPS)
    
    # Measure Read Speed
    t_cust_r = timeit.timeit(test_custom_reader, number=LOOPS)
    t_std_r = timeit.timeit(test_std_reader, number=LOOPS)

    # Cleanup
    if os.path.exists(FILENAME):
        os.remove(FILENAME)

    # --- RESULTS ---
    print(f"{'OPERATION':<15} | {'CUSTOM (sec)':<15} | {'STANDARD (sec)':<15} | {'RATIO'}")
    print("-" * 65)
    print(f"{'WRITE':<15} | {t_cust_w/LOOPS:<15.4f} | {t_std_w/LOOPS:<15.4f} | {t_cust_w/t_std_w:.1f}x slower")
    print(f"{'READ':<15} | {t_cust_r/LOOPS:<15.4f} | {t_std_r/LOOPS:<15.4f} | {t_cust_r/t_std_r:.1f}x slower")
    print("-" * 65)