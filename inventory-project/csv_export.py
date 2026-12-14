import csv

#1. De functie (deze zet je bij je andere functies)
def exporteer_naar_csv(producten, bestandsnaam="voorraad_export.csv"):
    with open(bestandsnaam, "w", newline="", encoding="utf-8") as f:
        schrijver = csv.DictWriter(f, fieldnames=["naam", "aantal"])
        schrijver.writeheader()
        schrijver.writerows(producten)
    print(f"Voorraad is geexporteerd naar '{bestandsnaam}'.")

#2. Jouw fictieve voorraadlijst + de aanroep
producten = [
    {"naam": "Laptop", "aantal": 7},
    {"naam": "Muis", "aantal": 15},
    {"naam": "Toetsenbord", "aantal": 12},
    {"naam": "Monitor", "aantal": 5}
]

exporteer_naar_csv(producten)