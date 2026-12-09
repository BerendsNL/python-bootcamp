from inventory import toon_producten, voeg_product_toe

# --- FUNCTIES ---
def toon_menu():
    print("\n--- Menu ---")
    print("1 = Producten tonen")
    print("2 = Producten toevoegen")
    print("0 = Afsluiten")


# ---Hoofdprogramma ---
print("Voorraadbeheer")
print("Welkom bij het voorraadbeheer systeem")

producten = [
    {"naam": "Laptop", "aantal": 7},
    {"naam": "Muis", "aantal": 15},
    {"naam": "Toetsenbord", "aantal": 12},
    {"naam": "Monitor", "aantal": 5}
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