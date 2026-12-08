#dictionaries
producten = [
    {"naam": "Laptop", "aantal": 7},
    {"naam": "Muis", "aantal": 15},
    {"naam": "Toetensbord", "aantal": 12}
]

#tuple voor vaste categorieën
vaste_categorieen = ("Electronica", "Kantoor", "Accessoires")
print("\nVaste categorieën (tuple):", vaste_categorieen)
print("Eerste categorie uit de tuple:", vaste_categorieen[0])

#Een set om dubbele categorieën te verwijderen
categorieen_met_dubbele = ["Elektronica", "Kantoor", "Elektronica", "Accessoires", "kantoor"]
unieke_categorieen = set(categorieen_met_dubbele)
print("Zonder dubbele categorieën (set):", unieke_categorieen)

#Menu om producten te tonen en toe te voegen
keuze = ""

while keuze != "0":
    print("\n---Menu ----")
    print("1 = Alle producten tonen")
    print("2 = Product toevoegen")
    print("0 = Afsluiten")

    keuze = input("Maak je keuze: ")

    if keuze =="1":
        print("\nAlle producten:")
        totaal_aantal = 0
        for product in producten:
            print(f"- {product['naam']}: {product['aantal']} stuks")
            totaal_aantal += product["aantal"]
        print("Totaal aantal producten:", totaal_aantal)

    elif keuze == "2":
        naam = input("Naam van het product: ")
        aantal = int(input("Aantal: "))
        producten.append({"naam": naam, "aantal": aantal})
        print(f"'{naam}' ({aantal} stuks) is toegevoegd!")

    elif keuze == "0":
        print("Programma afgesloten.")
    else:
        print("Ongeldige keuze, probeer opnieuw.")    