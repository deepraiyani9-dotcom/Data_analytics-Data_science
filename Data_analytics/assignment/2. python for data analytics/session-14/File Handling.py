# Program: UPI Text File Handling

lines = [
    "TXN01,01/12/2026,Rahul,500,SUCCESS\n",
    "TXN02,02/12/2026,Amit,300,SUCCESS\n",
    "TXN03,03/12/2026,Priya,700,FAILED\n",
    "TXN04,04/12/2026,Neha,200,SUCCESS\n",
    "TXN05,05/12/2026,Riya,450,SUCCESS\n",
    "TXN06,06/12/2026,Karan,600,FAILED\n",
    "TXN07,07/12/2026,Jay,800,SUCCESS\n",
    "TXN08,08/12/2026,Pooja,250,SUCCESS\n",
    "TXN09,09/12/2026,Raj,400,FAILED\n",
    "TXN10,10/12/2026,Meet,350,SUCCESS\n"
]

with open("upi_log.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)

with open("upi_log.txt", "a", encoding="utf-8") as f:
    f.write("TXN11,11/12/2026,Krish,550,SUCCESS\n")
    f.write("TXN12,12/12/2026,Dev,650,FAILED\n")

with open("upi_log.txt", "r", encoding="utf-8") as f:
    data = f.readlines()
    print("Line Count:", len(data))