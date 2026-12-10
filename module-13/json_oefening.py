import json

producten = [{"naam": "Laptop", "aantal": 5}]
with open("producten.json", "w", encoding="utf-8") as bestand:
    json.dump(producten, bestand, indent=2, ensure_ascii=False)