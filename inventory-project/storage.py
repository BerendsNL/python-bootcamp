import csv
import json
import os

from product import Product

BESTANDSNAAM = "voorraad.json"

def laad_producten():
    if not os.path.exists(BESTANDSNAAM):
        return [
            Product(1, "Laptop", 7, 799.00),
            Product(2, "Muis", 15, 9.99),
            Product(3, "Toetsenbord", 12, 14.99),
            Product(4, "Monitor", 5, 160)
        ]

    with open(BESTANDSNAAM, "r", encoding="utf-8") as bestand:
        data = json.load(bestand)
        return [Product.from_dict(item) for item in data]
    

def bewaar_producten(producten):
    data = [product.to_dict() for product in producten]
    with open(BESTANDSNAAM, "w", encoding="utf-8") as bestand:
        json.dump(data, bestand, indent=4)