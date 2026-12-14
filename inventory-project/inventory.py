def vraag_productnaam():
    while True:
        naam = input("Naam van het product: ").strip()
        if naam == "":
            print("Productnaam mag niet leeg zijn.")
            continue
        return naam

    def vraag_aantal():
        while True:
            try:
                aantal = int(input("Aantal: "))
                if aantal < 0:
                    print("Aantal mag niet negatief zijn.")
                    continue
                return aantal
            except ValueError:
               print("Voer een geheel getal in.")
 

def toon_producten(producten):
    print("\nhuidige voorraad:")
    if len(producten) == 0:
        print("Er zijn nog geen producten op voorraad.")
    else:
        for product in producten:
            print(f" - {product['naam']}: {product['aantal']} stuks")

def voeg_product_toe(producten):
    naam = input("Naam van het product: ")
    aantal = int(input("Aantal: "))
    producten.append({"naam": naam, "aantal": aantal})
    print(f"Bevestiging: '{naam}' ({aantal} stuks) is toegevoegd!")