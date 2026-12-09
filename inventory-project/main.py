# --- FUNCTIES ---
def toon_menu():
    print("\n--- Menu ---")
    print("1 = Producten tonen")
    print("2 = Producten toevoegen")
    print("0 = Afsluiten")

    def toon_producten(producten):
        print("\nHuidige voorraad:")
        if len(producten) ==0:
            print("er zijn nog geen producten op voorraad.")
        else:
            for product in producten:
                print(f" - {product['naam']}: {product['aantal']} stuks")

def voeg_product_toe(producten):
    naam = input("Naam van het product: ")
    aantal = int(input("Aantal: "))
    producten.append({"naam": naam, "aantal": aantal})
    print(f"Bevestiging: '{naam} ({aantal} stuks) is toegevoegd!")  


    # ---Hoofdprogramma ---
    print("Voorraadbeheer")
    print("Welkom bij het voorraadbeheer systeem")

    producten = [
        {"naam": "Laptop", "aantal": 7},
        {"naam": "Muis", "aantal": 15},
        {"naam": "Toetsenbord", "aantal": 12}
    ]

    keuze = ""
    while keuze != "0":
        toon_menu()
        keuze = input("Maak je keuze: ")

        if keuze == "1":
           toon_producten(producten)
        elif keuze == "2":
            voeg_product_toe(producten)
        elif keuze == "0":
            print("Programma wordt afgesloten...")
        else:
            print("Ongeldige keuze, probeer opnieuw.")