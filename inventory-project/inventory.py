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