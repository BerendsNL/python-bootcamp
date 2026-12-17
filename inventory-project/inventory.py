from product import Product


@classmethod
def from_dict(cls, data):
        return cls(data["id"], data["naam"], data["aantal"]. data["prijs"])  
             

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

def vraag_prijs():
    while True:
        try:
            invoer = input("Prijs (€): ").replace(",", ".")
            prijs = float(invoer)
            if prijs < 0:
                print("Prijs mag niet negatief zijn.")
                continue
            return round(prijs, 2)
        except ValueError:
            print("Voer een geldig bedrag in.")            

def toon_producten(producten):
    print("\nHuidige voorraad:")
    if len(producten) == 0:
        print("Er zijn nog geen producten op voorraad.")
    else:
        for product in producten:
            print(f" - [ID: {product.id}] {product.naam}: {product.aantal} stuks | €{product.prijs:.2f} ({product.get_status()})")

def voeg_product_toe_logica(producten, naam, aantal, prijs):
    naam = naam.strip()
    if naam == "":
        raise ValueError("Productnaam mag niet leeg zijn.")
    if not isinstance(aantal, int) or isinstance(aantal, bool) or aantal < 0:
        raise ValueError("Aantal moet een positief geheel getal zijn.")
    if not isinstance(prijs, (int, float)) or isinstance(prijs, bool) or prijs < 0:
        raise ValueError("Prijs moet een positief getal zijn.")

    # Als product al bestaat: verhoog de voorraad
    for product in producten:
        if product.naam.lower() == naam.lower():
            product.aantal += aantal
            product.prijs = round(float(prijs), 2)
            return product

    # Anders: voeg nieuw product toe met oplopend ID
    if len(producten) > 0:
        nieuw_id = max(product.id for product in producten) + 1
    else:
        nieuw_id = 1

    nieuw_product = Product(nieuw_id, naam, aantal, round(float(prijs), 2))
    producten.append(nieuw_product)
    return nieuw_product        

def voeg_product_toe(producten):
    from storage import bewaar_producten

    naam = vraag_productnaam()
    aantal = vraag_aantal()
    prijs = vraag_prijs()

    product = voeg_product_toe_logica(producten, naam, aantal, prijs)
    bewaar_producten(producten)
    print(f"\nProduct '{product.naam}' bijgewerkt (ID: {product.id}, nieuw aantal: {product.aantal}, prijs: €{product.prijs:.2f}) en opgeslagen.")

def zoek_product(producten):
    zoekterm = input("Voer (een deel van) de productnaam in: ").strip().lower()
    if zoekterm == "":
        print("Zoekterm mag niet leeg zijn.")
        return

    gevonden = [p for p in producten if zoekterm in p.naam.lower()]

    if len(gevonden) == 0:
        print(f"Geen producten gevonden met '{zoekterm}'.")
    else:
        print(f"\nGevonden producten voor '{zoekterm}':")
        for product in gevonden:
            print(f" - [ID: {product.id}] {product.naam}: {product.aantal} stuks ({product.get_status()})")

def verwijder_product(producten):
    from storage import bewaar_producten

    if len(producten) == 0:
        print("Er zijn geen producten om te verwijderen.")
        return

    toon_producten(producten)
    naam = input("\nTyp de exacte naam van het product dat je wilt verwijderen: ").strip()

    for product in producten:
        if product.naam.lower() == naam.lower():
            producten.remove(product)
            bewaar_producten(producten)
            print(f"\nProduct '{product.naam}' (ID: {product.id}) is verwijderd uit de voorraad.")
            return

    print(f"product '{naam}' is niet gevonden in de voorraad.")                        