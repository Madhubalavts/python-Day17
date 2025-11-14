def log_reader(filename, keyword):
    with open(filename, "r") as file:
        for line in file:
            if keyword in line:
                yield line.strip()


# Using the generator
log_gen = log_reader("server_logs.txt", "ERROR")

# Print all error messages from the log file
for error_line in log_gen:
    print(error_line)
