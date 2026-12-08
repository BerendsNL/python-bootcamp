print("Voorraadbeheer")
print("Welkom bij het voorraadbeheer systeem")

keuze = ""
while keuze != "0":
    print("\n--- Menu ---")
    print("1 = Producten tonen")
    print("2 = Producten toevoegen")
    print("0 = Afsluiten")

    keuze = input("Maak je keuze: ")

    if keuze == "1":
        print("Hier komen straks de prioducten te staan.:")
    elif keuze =="2":
        print("Bevestiging: product is toegevoegd!")
    elif keuze == "0":
        print("Programma wordt afgesloten...")
    else:
        print("Ongeldinge keuze, probeer opnieuw.")            