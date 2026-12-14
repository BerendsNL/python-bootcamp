import csv

Rijen = [
    {"naam": "Laptop", "aantal": 7},
    {"naam": "Muis", "aantal": 15},
    {"naam": "Toetsenbord", "aantal": 12},
    {"naam": "Monitor", "aantal": 5}

]
with open("export.csv", "w", newline= "", encoding="utf-8") as f:
    Schrijven = csv.DictWriter(f, fieldnames=["naam", "aantal"])
    Schrijven.writeheader()
    Schrijven.writerows (Rijen)