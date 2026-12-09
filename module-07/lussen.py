while True:
    print("\n--- Menu ---")
    print("1 = Begroeten")
    print("0 = Stoppen")

    keuze = input("Maak een keuze: ").strip()

    if keuze == "1":
        print("Hallo")
    elif keuze == "0":
        print("Programma gestopt")
        break
    else:
        print("Ongeldige keuze, kies 1 of 0.")    