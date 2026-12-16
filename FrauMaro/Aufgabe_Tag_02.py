"""Schreibe eine Funktion `next_step(current_step)`, die für einen
Schritt eines einfachen Ablaufs den Nachfolger zurückgibt.

Auf "start" folgt der String "process",
auf "process" folgt der String "output".

Löse das mit einem Dictionary oder mit if/elif.

Für "output" und alle unbekannten Schritte gib None zurück.
Die Eingabe ist ein String."""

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
    if "start" == current_step:
        return "process"
    elif "process" == current_step:
        return "output"
    else:
        return None

print(next_step("start"))  
print(next_step("process"))    
print(next_step("output"))  
print(next_step("unknown"))  



"""Nachmittag:
Du hast die Aufgabe, die Punktestände eines E-Sport-Turniers auszuwerten. Leider hat das Messsystem einen Bug: Manchmal wurden 
fehlerhafte Werte wie 0 oder negative Zahlen (Abstürze) aufgezeichnet.

Deine Aufgabe ist es, die Daten zu bereinigen und das Gesamtergebnis auszuwerten.
Vervollständige den untenstehenden Python Code, um die notwendige funktionalität

Python Code:"""
# Rohdaten direkt aus dem Turnier-System (mit Fehlern)

raw_scores = [1500, -50, 2300, 0, 4200, 1800, -10, 3100, 0, 2700]
print("Rohdaten:", raw_scores)


# 1. SCHRITT: Daten säubern (Nullen und negative Werte entfernen)

cleanedScores = [score for score in raw_scores if score > 0]
print("Bereinigte Daten:", cleanedScores)

# 2. SCHRITT: Auswerten (Summe berechnen)

cleanedScoresSum = sum(cleanedScores)
print("Summe:", cleanedScoresSum)

# 3. Schritt: Durchschnitt ermitteln

avgSum = cleanedScoresSum / len(cleanedScores)
print("Ducrchschnitt:", avgSum)

# 4. SCHRITT: Leistungsstufe bestimmen
#   3000 oder mehr = Profi
#   2000 bis 3000 (exklusiv) = Fortgeschritten
#   Alles darunter = Casual
#   sonst "Keine gültigen Daten"

def level(score):
    if score >= 3000:
        return "Profi"
    elif score >= 2000:
        return "Fortgeschritten"
    elif score > 0:
        return "Casual"
    else:
        return "Keine gültigen Daten"

for score in cleanedScores:
    print("Level:", score, level(score))    




