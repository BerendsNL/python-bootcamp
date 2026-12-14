# --- Testbare Logica (geen input of print)---
def voeg_product_toe_logica(producten, naam, aantal):
    naam = naam.strip()
    if naam == "":
        raise ValueError("Productnaam mag niet leeg zijn.")
    if not isinstance(aantal, int) or aantal < 0:
        raise ValueError("Aantal moet een positief geheel getal zijn.")
        
    # Als product al bestaat: verhoog de voorraad
    for product in producten:
        if product["naam"].lower() == naam.lower():
            product["aantal"] += aantal
            return producten
            
            
    #Anders: voeg nieuw product toe
    producten.append({"naam": naam, "aantal": aantal})
    return producten
    
    
# --- Gebruikersinterface (UI) ----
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
            
def voeg_product_toe_ui(producten):
    naam = vraag_productnaam()
    aantal = vraag_aantal()
    voeg_product_toe_logica(producten, naam, aantal)
    print(f"Bevestiging: '{naam}' ({aantal} stuks) is toegevoegd.")
        