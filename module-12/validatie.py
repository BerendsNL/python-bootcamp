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

def vraag_productnaam():
    while True:
        naam = input("Naam van het product: ").strip()
        if naam == "":
            print("Productnaam mag niet leeg zijn.")
            continue
        return naam


# Hier roep je beide functies aan om ze te testen:
gekozen_naam = vraag_productnaam()
resultaat = vraag_aantal()

print(f"Geaccepteerd: {gekozen_naam} ({resultaat} stuks)")
            