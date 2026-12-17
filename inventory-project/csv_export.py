import csv


def exporteer_naar_csv(
    producten,
    bestandsnaam="voorraad_export.csv"
):
    with open(
        bestandsnaam,
        "w",
        newline="",
        encoding="utf-8"
    ) as bestand:

        schrijver = csv.DictWriter(
            bestand,
            fieldnames=["naam", "aantal"]
        )

        schrijver.writeheader()
        schrijver.writerows(producten)

    print(f"Voorraad geëxporteerd naar '{bestandsnaam}'.")