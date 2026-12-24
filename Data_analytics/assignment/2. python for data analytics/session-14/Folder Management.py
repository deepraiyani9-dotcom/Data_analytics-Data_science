# Program: UPI Output Folder Management

from pathlib import Path
import shutil

folder = Path("upi_output")
folder.mkdir(exist_ok=True)

files = ["upi_log.txt", "upi_payments.csv", "payee_summary.json"]

for file in files:
    source = Path(file)
    destination = folder / file
    shutil.copy(source, destination)

    print(file, "Exists:", destination.exists())
    print("Size:", destination.stat().st_size, "bytes")

print("CSV Files:", list(folder.glob("*.csv")))