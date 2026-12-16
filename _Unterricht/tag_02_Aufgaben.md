# Aufgaben Tag 02
0. Erstelle deine Lösung innerhalb deines Ordners unseres Repos und pushe sie in den main branch, sobald du fertig bist (oder kurz vor Feierabend)

Morgens:
1. Schreibe eine Funktion `next_step(current_step)`, die für einen
Schritt eines einfachen Ablaufs den Nachfolger zurückgibt.
- Auf "start" folgt der String "process"
- auf "process" folgt der String "output"

Löse das mit einem Dictionary oder mit if/elif.

Für "output" und alle unbekannten Schritte gib `None` zurück.
Die Eingabe ist ein String.

Lösung:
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

Nachmittag:
2. Du hast die Aufgabe, die Punktestände eines E-Sport-Turniers auszuwerten. Leider hat das Messsystem einen Bug: Manchmal wurden fehlerhafte Werte wie 0 oder negative Zahlen (Abstürze) aufgezeichnet.

Deine Aufgabe ist es, die Daten zu bereinigen und das Gesamtergebnis auszuwerten.
Vervollständige den untenstehenden Python Code, um die notwendige funktionalität

Python Code:
```python
# Rohdaten direkt aus dem Turnier-System (mit Fehlern)
raw_scores = [1500, -50, 2300, 0, 4200, 1800, -10, 3100, 0, 2700]
print("Rohdaten:", raw_scores)

# 1. SCHRITT: Daten säubern (Nullen und negative Werte entfernen)

# 2. SCHRITT: Auswerten (Summe berechnen)

# 3. Schritt: Durchschnitt ermitteln

# 4. SCHRITT: Leistungsstufe bestimmen
#   3000 oder mehr = Profi
#   2000 bis 3000 (exklusiv) = Fortgeschritten
#   Alles darunter = Casual
#   sonst "Keine gültigen Daten"


```
 