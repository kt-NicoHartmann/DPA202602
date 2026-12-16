# Rohdaten direkt aus dem Turnier-System (mit Fehlern)
raw_scores = [1500, -50, 2300, 0, 4200, 1800, -10, 3100, 0, 2700]
print("Rohdaten:", raw_scores)

# 1. SCHRITT: Daten säubern (Nullen und negative Werte entfernen)
def clean_data(raw_data):
    return [score for score in raw_data if score > 0]

cleaned_scores = clean_data(raw_scores)
print("Saubere Daten:", cleaned_scores)

# 2. SCHRITT: Auswerten (Summe berechnen)
total_score = sum(cleaned_scores)
print(f"Summe: {total_score}")

# 3. Schritt: Durchschnitt ermitteln
average_score = total_score / len(cleaned_scores)
print(f"Durchschnitt: {average_score:.2f}")

# 4. SCHRITT: Leistungsstufe bestimmen
#   3000 oder mehr = Profi
#   2000 bis 3000 (exklusiv) = Fortgeschritten
#   Alles darunter = Casual
#   sonst "Keine gültigen Daten"
def check_level(check_score):
    if check_score >= 3000:
        return "Profi"
    elif check_score >= 2000:
        return "Fortgeschritten"
    elif check_score > 0:
        return "Casual"
    else:
        return "Keine gültigen Daten"

#Testaufrufe für die Funktion check_level    
your_level = check_level(average_score)
print(f"Dein Skilllevel ist bei: {your_level}")
# im Testfall 2600 => Fortgeschritten