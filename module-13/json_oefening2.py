import json

try:
    with open("producten.json", "r", encoding="utf-8") as bestand:
       producten = json.load(bestand)
except FileNotFoundError:
    # Bestand bestaat nog niet: veilig om met een lege lijst te starten
    producten = []
except json.jsonDecodeError:
    #Bestand bestaat wel, maar is beschadigd: NIET stilzwijgend overschrijven!
    print("FOUT: producten.json is beschadigd en kan niet worden gelezen.")
    print("Herstel het bestand eerst om dataverlies te voorkomen.")
    producten = None # of gebruik exit() om het programma direct te stoppen

if producten is not None:    
    print("Geladen producten:", producten)