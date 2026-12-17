from csv_export import exporteer_naar_csv
from inventory import (
    toon_producten,
    verwijder_product,
    voeg_product_toe,
    vraag_aantal,
    vraag_prijs,
    vraag_productnaam,
    zoek_product,
)
from storage import laad_producten


# --- FUNCTIES ---
def toon_welkom():
    breedte = 45
    print("=" * breedte)
    print("VOORRAADBEHEER" .center(breedte))
    print("=" * breedte)
    print("\nWelkom bij het voorraadbeheer systeem!")
    print("Beheer hier eenvoudig de huidige voorraad.")
    print("_" * breedte)

def toon_menu():
    print("\n--- Menu ---")
    print("1 = Producten tonen")
    print("2 = Producten toevoegen")
    print("3 = Product invoeren en tonen")
    print("4 = Fictieve voorraad exporteren naar CSV")
    print("5 = Zoeken op productnaam")
    print("6 = Product verwijderen")
    print("0 = Afsluiten")


def vraag_product_invoer():
    naam = vraag_productnaam()
    aantal = vraag_aantal()
    prijs = vraag_prijs()
    print(f"\nJe hebt ingevoerd: {naam} (aantal: {aantal}, prijs: €{prijs:.2f})")

# ---Hoofdprogramma ---
toon_welkom()
producten = laad_producten()

keuze = ""
while keuze != "0":
    toon_menu()
    keuze = input("Maak je keuze: ")

    if keuze == "1":
        toon_producten(producten)
    elif keuze == "2":
        voeg_product_toe(producten)
    elif keuze == "3":
        vraag_product_invoer()
    elif keuze == "4":
        fictieve_producten = [
            {"naam": "Laptop", "aantal": 7},
            {"naam": "Muis", "aantal": 15},
            {"naam": "Toetsenbord", "aantal": 12},
            {"naam": "Monitor", "aantal": 5}
        ]
        exporteer_naar_csv(fictieve_producten)

    elif keuze == "5":
        zoek_product(producten)
    elif keuze == "6":
        verwijder_product(producten)    
    elif keuze == "0":
            print("Programma wordt afgesloten...")          
    else:
        print("Ongeldige keuze, probeer opnieuw.")