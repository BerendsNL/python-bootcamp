# Inventory Project

Een eenvoudig voorraadbeheerprogramma geschreven in Python.

---

## Functionaliteiten

- Producten toevoegen, verwijderen en zoeken.
- Voorraad bekijken en verhogen.
- Unieke product-ID's.
- Automatische voorraadstatus.
- Invoervalidatie en foutafhandeling.
- JSON-opslag.
- CSV-export.
- Automatische unit tests.

## Installatie

**Vereisten:** Python 3.

Er zijn geen externe packages nodig.

### Virtuele omgeving aanmaken

```bash
python -m venv venv
```

### Virtuele omgeving activeren (Windows)

```bash
venv\Scripts\activate
```

## Programma starten

```bash
python main.py
```

## Tests uitvoeren

```bash
python -m unittest discover -v
```

## Projectstructuur

| Bestand | Functie |
|---|---|
| main.py | Hoofdprogramma |
| inventory.py | Voorraadbeheer |
| storage.py | JSON-opslag en CSV-export |
| test_inventory.py | Automatische tests |

## Doel

Opdracht uit de Python bootcamp om een voorraadbeheerprogramma te coderen.