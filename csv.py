import csv

def csv_reader(file_path, filter_func=None):

    with open(file_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)  # Read rows as dictionaries
        for row in reader:
            if filter_func is None or filter_func(row):
                yield row


# 🧩 Example Usage
if __name__ == "__main__":
    # Define a filtering condition (Salary > 50000)
    def salary_filter(row):
        try:
            return float(row["Salary"]) > 50000
        except (KeyError, ValueError):
            return False

    # Path to your large CSV file
    file_path = "employees.csv"

    # Use the generator to read and process filtered rows
    for record in csv_reader(file_path, filter_func=salary_filter):
        print(record)
