# Program: File Handling with Exceptions

def check_file(path):
    try:
        with open(path) as f:
            rows = f.readlines()
    except FileNotFoundError:
        print("File not found:", path)
    else:
        print("Row Count:", len(rows))
    finally:
        print("file check done")

check_file("upi_payments.csv")
check_file("upi_paymnts.csv")