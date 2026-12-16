# Aufgaben Tag 02

0. Erstelle deine Lösung innerhalb deines Ordners unseres Repos und pushe sie in den main branch, sobald du fertig bist (oder kurz vor Feierabend).

    [LINK ZUM REPO](https://github.com/kt-NicoHartmann/DPA202602/)

    Deine Lösung sollte ein Jupyter-Notebbok sein (Endung .ipynb). Kopiere die Aufgabenstellung in einer MarkDown-Zelle und den gegebenen Code, sowie deine Lösung in eine Python-Zelle.

## Morgens

Schreibe eine Funktion `next_step(current_step)`, die für einen Schritt eines einfachen Ablaufs den Nachfolger zurückgibt.
- Auf `"start"` folgt der String `"process"`
- auf `"process"` folgt der String `"output"`

Löse das mit einem Dictionary oder mit `if`/`elif`.

Für `"output"` und alle unbekannten Schritte gib `None` zurück.
Die Eingabe ist ein String.

### Lösung

```python
def next_step(current_step):
    """Schreibe eine Funktion next_step(current_step), die für einen Schritt
    eines einfachen Ablaufs den Nachfolger zurückgibt.

    >>> next_step("start")
    'process'
    >>> next_step("process")
    'output'
    >>> next_step("output") is None
    True
    >>> next_step("unknown") is None
    True
    """
    if current_step == "start":
        return "process"
    elif current_step == "process":
        return "output"
    else:
        return None
```

## Nachmittag

1. Du hast die Aufgabe, die Punktestände eines E-Sport-Turniers auszuwerten. Leider hat das Messsystem einen Bug: Manchmal wurden fehlerhafte Werte wie 0 oder negative Zahlen (Abstürze) aufgezeichnet.

    Deine Aufgabe ist es, die Daten zu bereinigen und das Gesamtergebnis auszuwerten.
Vervollständige den untenstehenden Python Code, um die notwendige Funktionalität umzusetzen.

### Gegebener Code:

```python
# Rohdaten direkt aus dem Turnier-System (mit Fehlern)
raw_scores = [1500, -50, 2300, 0, 4200, 1800, -10, 3100, 0, 2700]
print("Rohdaten:", raw_scores)

# 1. SCHRITT: Daten säubern (Nullen und negative Werte entfernen)

# 2. SCHRITT: Auswerten (Summe berechnen)

# 3. SCHRITT: Durchschnitt ermitteln und 4. SCHRITT: Leistungsstufe bestimmen
```

2. Paket-Gewichte im Versandlager prüfen

    Ein Versandband misst Pakete in Kilogramm. Werte `<= 0` sind Sensorfehler, Werte über `25` kg müssen als Sperrgut markiert werden.

```python
weights = [4.5, 0, 12.0, -2.3, 28.4, 25.0, 1.2]
valid_weights = []
bulky_count = 0

# 1. SCHRITT: Nur gültige Gewichte (> 0) in valid_weights speichern
#    und zählen, wie viele Pakete über 25 kg wiegen (bulky_count).

# 2. SCHRITT: Gesamtgewicht aller gültigen Pakete berechnen.

# 3. SCHRITT: Ausgabe mit if/elif/else:
#    Wenn keine gültigen Pakete vorhanden sind -> "Keine gültigen Pakete"
#    Sonst Gesamtgewicht und Anzahl der Sperrgut-Pakete ausgeben.
```

3. Lagerbestand mit Dictionary und Tuple abgleichen

    
    Ein Lager führt für Artikel ein Tuple `(bestand, mindestbestand)` in einem Dictionary. Prüfe mit einer Schleife, welche Artikel nachbestellt werden müssen.

```python
inventory = {
    "Tastatur": (12, 10),
    "Maus": (4, 8),
    "Monitor": (15, 5),
    "USB-Kabel": (0, 20),
    "Headset": (8, 8),
}

reorder_list = []

# 1. SCHRITT: Durchlaufe inventory mit einer for-Schleife.
#    Prüfe für jedes Produkt: Wenn bestand < mindestbestand,
#    füge den Produktnamen zu reorder_list hinzu.

# 2. SCHRITT: Wenn reorder_list nicht leer ist, gib aus,
#    welche Artikel nachbestellt werden müssen.
#    Sonst gib "Alle Bestände ausreichend" aus.
```

### Fallstudie 3: Akku-Ladung per while-Schleife simulieren
Eine Powerbank lädt ein Gerät in Schritten. Solange der Ladestand unter `100` liegt und kein Überhitzungs-Alarm (`temp > 42`) eintritt, wird weiter geladen.

```python
battery = 65
temperatures = [35, 37, 39, 41, 43, 44]
step = 0

# 1. SCHRITT: Nutze eine while-Schleife, solange battery < 100
#    und step kleiner als die Länge von temperatures ist.
#    Hole die aktuelle Temperatur über temperatures[step].
#    Wenn Temperatur > 42 -> Ladeabbruch ("Überhitzung") und Schleife beenden.
#    Sonst erhöhe battery um 10 (maximal auf 100) und erhöhe step um 1.

# 2. SCHRITT: Gib am Ende den finalen Ladestand aus.
```