# Aufgaben Tag 03
0. Erstelle deine Lösung innerhalb deines Ordners unseres Repos und pushe sie in den main branch, sobald du fertig bist (oder kurz vor Feierabend).

    [LINK ZUM REPO](https://github.com/kt-NicoHartmann/DPA202602/)

    Deine Lösung sollte ein Jupyter-Notebook sein (Endung .ipynb). Kopiere die Aufgabenstellung in einer MarkDown-Zelle und den gegebenen Code, sowie deine Lösung in eine Python-Zelle.
---

## 1: Sensor-Daten aus einer CSV-Datei auswerten

Ein Temperatursensor schreibt stündliche Messwerte in eine CSV-Datei. Leider enthält die Datei manchmal fehlerhafte Texte (z. B. `"ERR"` oder leere Felder) sowie unrealistische Ausreißer unter `-50` Grad oder über `60` Grad.

```python
import csv

# Beispieldaten zum Erstellen einer Test-CSV-Datei (einfach unverändert ausführen)
sample_csv = """uhrzeit;temperatur
08:00;18.5
09:00;ERR
10:00;21.0
11:00;-99.9
12:00;24.3
13:00;
14:00;25.1
"""

with open("wetterdaten.csv", mode="w", encoding="utf-8") as file:
    file.write(sample_csv)


# 1. SCHRITT: Definiere eine Funktion load_valid_temperatures(filepath).
#    - Öffne die CSV-Datei im Lesemodus (Trennzeichen ist ';').
#    - Überspringe die Kopfzeile.
#    - Nutze try/except (ValueError), um den Temperatur-String in einen float umzuwandeln.
#      Fehlerhafte Einträge sollen übersprungen werden.
#    - Behalte nur gültige Temperaturen zwischen -50 und 60 Grad (inklusive).
#    - Gib die Liste der gültigen float-Werte zurück.

# 2. SCHRITT: Definiere eine Funktion analyze_temperatures(temps).
#    - Wenn die Liste leer ist, gib None zurück.
#    - Berechne Minimum, Maximum und Durchschnitt (auf 2 Nachkommastellen gerundet).
#    - Gib die Ergebnisse als Dictionary zurück (z. B. {"min": ..., "max": ..., "avg": ...}).

# 3. SCHRITT: Rufe beide Funktionen nacheinander auf und gib das Ergebnis-Dictionary aus.
```

---

## 2: Rabattaktion im Online-Shop (List Comprehensions & Lambda)

Für einen Sale sollen Produktpreise automatisch gefiltert, rabattiert und nach dem neuen Preis sortiert werden.

```python
products = [
    {"name": "Gaming-Maus", "price": 59.99, "in_stock": True},
    {"name": "Mechanische Tastatur", "price": 129.00, "in_stock": True},
    {"name": "USB-Hub", "price": 19.50, "in_stock": False},
    {"name": "4K-Monitor", "price": 349.00, "in_stock": True},
    {"name": "Mauspad", "price": 14.99, "in_stock": True},
    {"name": "Webcam", "price": 89.00, "in_stock": False},
]


# 1. SCHRITT: Nutze eine List Comprehension, um aus 'products' nur die Artikel
#    herauszufiltern, die auf Lager sind ('in_stock' == True) UND mindestens 50 Euro kosten.

# 2. SCHRITT: Definiere eine Funktion apply_discount(product_list, discount_percent=15).
#    - Erstelle mithilfe einer List Comprehension eine neue Liste von Dictionaries.
#    - Jedes Dictionary soll "name" und den neuen "sale_price" (abzüglich Rabatt,
#      gerundet auf 2 Nachkommastellen) enthalten.
#    - Gib die neue Liste zurück.

# 3. SCHRITT: Sortiere die zurückgegebene Liste aufsteigend nach "sale_price".
#    Nutze dafür sorted() und eine lambda-Funktion als key-Parameter.

# 4. SCHRITT: Gib die sortierten Sale-Produkte formatiert in der Konsole aus.
```

---

## 3: Benutzer-Konfiguration sicher als JSON verwalten

Eine Anwendung speichert Benutzereinstellungen in einer JSON-Datei. Beim ersten Start existiert die Datei noch nicht oder könnte beschädigt sein.

```python
import json

DEFAULT_CONFIG = {
    "username": "Gast",
    "theme": "light",
    "notifications": True,
    "max_items": 20,
}


# 1. SCHRITT: Definiere eine Funktion load_config(filepath).
#    - Versuche, die JSON-Datei mit json.load() zu laden und das Dictionary zurückzugeben.
#    - Fange mit try/except die Fehler FileNotFoundError und json.JSONDecodeError ab:
#      Gib in beiden Fällen eine passende Warnmeldung aus und gib stattdessen
#      eine Kopie von DEFAULT_CONFIG zurück.

# 2. SCHRITT: Definiere eine Funktion update_setting(config, key, value).
#    - Prüfe, ob 'key' bereits als Schlüssel in 'config' existiert.
#    - Wenn ja: Aktualisiere den Wert und gib True zurück.
#    - Wenn nein: Gib eine Fehlermeldung ("Unbekannte Einstellung") aus und gib False zurück.

# 3. SCHRITT: Definiere eine Funktion save_config(filepath, config).
#    - Speichere das Dictionary 'config' formatiert (indent=4) in der JSON-Datei.

# 4. SCHRITT: Teste den gesamten Ablauf:
#    - Konfiguration laden ("config.json")
#    - "theme" auf "dark" ändern und einen ungültigen Key (z. B. "font_size") testen
#    - Aktualisierte Konfiguration speichern
```

---

## 4: Bestell-Importer (CSV zu JSON Pipeline mit Validierung)

Ein System exportiert Bestellungen als CSV. Deine Aufgabe ist es, valide Bestellungen zu filtern, den Gesamtpreis pro Bestellung zu berechnen und alles als JSON-Bericht zu exportieren.

```python
import csv
import json

# Testdaten anlegen (einfach unverändert ausführen)
orders_csv = """order_id,customer,quantity,unit_price
1001,Anna,2,19.99
1002,Ben,0,49.50
1003,Clara,3,abc
1004,David,-1,15.00
1005,Elena,5,9.99
"""

with open("orders.csv", mode="w", encoding="utf-8") as file:
    file.write(orders_csv)


# 1. SCHRITT: Definiere eine Funktion parse_order_row(row).
#    - 'row' ist ein Dictionary (z. B. aus csv.DictReader).
#    - Versuche mit try/except (ValueError, KeyError), 'quantity' in int und
#      'unit_price' in float umzuwandeln.
#    - Prüfe, ob quantity > 0 und unit_price > 0 sind.
#    - Wenn alles gültig ist: Gib ein neues Dictionary mit "order_id", "customer"
#      und "total" (quantity * unit_price, gerundet auf 2 Nachkommastellen) zurück.
#    - Bei ungültigen Werten oder Fehlern gib None zurück.

# 2. SCHRITT: Definiere eine Funktion process_orders(csv_path, json_path).
#    - Lies die CSV-Datei mit csv.DictReader ein.
#    - Wandle alle Zeilen mithilfe von parse_order_row() um.
#    - Nutze eine List Comprehension, um alle None-Werte auszusortieren.
#    - Sortiere die gültigen Bestellungen absteigend nach "total" (mit lambda).
#    - Speichere die sortierte Liste in 'json_path'.
#    - Gib die Anzahl der erfolgreich verarbeiteten Bestellungen zurück.

# 3. SCHRITT: Rufe process_orders("orders.csv", "valid_orders.json") auf und
#    gib aus, wie viele Bestellungen erfolgreich exportiert wurden.
```