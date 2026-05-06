import csv

file_name = "data.csv"

try:
    with open(file_name, 'r', newline='') as file:
        reader = csv.reader(file)

        # Skip header row (uncomment if needed)
        header = next(reader, None)

        # Count rows efficiently
        row_count = sum(1 for row in reader)

    print("Total number of rows in the CSV file:", row_count)

except FileNotFoundError:
    print("Error: File not found. Please check the file path.")

except Exception as e:
    print("An error occurred:", e)