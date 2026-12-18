# Aufgaben Tag 04
0. Erstelle deine Lösung innerhalb deines Ordners unseres Repos und pushe sie in den main branch, sobald du fertig bist (oder kurz vor Feierabend).

    [LINK ZUM REPO](https://github.com/kt-NicoHartmann/DPA202602/)
    
    Deine Lösung sollte ein Jupyter-Notebook sein (Endung .ipynb). Kopiere die Aufgabenstellung in einer MarkDown-Zelle und den gegebenen Code, sowie deine Lösung in eine Python-Zelle.

---

### 1: Fahrzeugflotte mit Vererbung und Methode abbilden
Modellere eine kleine Flotte mit einer Basisklasse und einer abgeleiteten Klasse. Nutze PEP-8-konforme Benennung und schreibe einen einfachen Test.

```python
class Fahrzeug:
    """Basisklasse für Fahrzeuge in der Flotte."""

    def __init__(self, marke, km_stand):
        # 1. SCHRITT: Attribute marke und km_stand speichern.
        self.marke = marke
        self.km_stand = km_stand

    def fahren(self, strecke):
        # 2. SCHRITT: Strecke prüfen (nur positive Werte addieren)
        #    und km_stand aktualisieren.
        pass


class Elektrofahrzeug(Fahrzeug):
    """Abgeleitete Klasse mit Akku-Ladestand in Prozent (0 bis 100)."""

    def __init__(self, marke, km_stand, akku_prozent):
        # 3. SCHRITT: Konstruktor der Elternklasse aufrufen und akku_prozent setzen.
        pass

    def fahren(self, strecke):
        # 4. SCHRITT: Akkuverbrauch berechnen (z. B. 0.2 % pro km) und
        #    km_stand sowie akku_prozent aktualisieren (akku_prozent nicht unter 0).
        pass


# 5. SCHRITT: Instanzen anlegen, Methoden aufrufen und das Ergebnis
#    prüfen.
```

---

### 2: Sensorwerte eines Gewächshauses mit NumPy bereinigen und skalieren
Ein 2D-NumPy-Array enthält Temperatur- und Luftfeuchtigkeitswerte (Spalte 0: Temperatur in °C, Spalte 1: Luftfeuchtigkeit in %). Einzelne Ausreißer sind als `np.nan` markiert.

```python
import numpy as np

# Zeilen: Messzeitpunkte | Spalten: [Temperatur_C, Luftfeuchte_Prozent]
sensor_data = np.array([
    [21.5, 55.0],
    [22.0, np.nan],
    [24.5, 60.0],
    [np.nan, 58.0],
    [20.0, 52.0],
    [23.0, 62.0],
])

# 1. SCHRITT: Temperatur-Spalte und Luftfeuchte-Spalte per Indexing trennen.

# 2. SCHRITT: Mittelwerte ohne NaN berechnen (np.nanmean) und fehlende Werte
#    (np.isnan) im jeweiligen Array ersetzen.

# 3. SCHRITT: Per Broadcasting die Temperaturen um +1.5 °C Kalibrier-Offset
#    anpassen und einen neuen bereinigten Datensatz zusammensetzen.

# 4. SCHRITT: Kennzahlen (Minimum, Maximum, Mittelwert) ausgeben und
#    prüfen, ob die Array-Form stimmt.
```

---

### 3: Monatsumsätze visualisieren und Ausreißer prüfen
Du hast Monatswerte eines Online-Shops und möchtest sie übersichtlich als Diagramm darstellen sowie einen Logikfehler beim Berechnen des Jahresdurchschnitts beheben.

```python
import matplotlib.pyplot as plt

monate = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun"]
umsaetze = [12400, 13100, 9800, 15200, 16900, 18400]
zielwerte = [13000, 13000, 13500, 14000, 15000, 16000]

# Bug-Hinweis: In einer früheren Version wurde durch len(umsaetze) - 1 geteilt
# und der letzte Monat vergessen.

# 1. SCHRITT: Korrekten Durchschnittsumsatz und Zielerreichung pro Monat
#    berechnen (z. B. Umsatz >= Zielwert).

# 2. SCHRITT: Ein Matplotlib-Diagramm erstellen (Liniendiagramm für Umsätze
#    und Zielwerte, Titel, Achsenbeschriftungen, Legende und Grid).

# 3. SCHRITT: Diagramm anzeigen oder speichern (plt.show() / plt.savefig()).
```

---

### 4: Rabatt-Funktion debuggen, sauber formatieren und testen
Eine Funktion zur Berechnung von Endpreisen enthält einen Bug bei Rabatten außerhalb des gültigen Bereichs und verstößt gegen PEP-8-Regeln.

```python
# Fehlerhafte Funktion (enthält Logik- und Stilfehler):
def berechne_preis(preis,rabatt_prozent):
  if rabatt_prozent<0 or rabatt_prozent>100:
    return preis
  endpreis=preis-(preis*rabatt_prozent/100)
  return round(endpreis,2)


# 1. SCHRITT: Funktion nach PEP 8 formatieren (Leerzeichen, Einrückung,
#    Docstring) und überlegen, ob ungültige Rabatte einen Fehler (ValueError)
#    auslösen oder anders behandelt werden sollen.

# 2. SCHRITT: Einen Fehler mit try/except beim Aufruf abfangen, falls ein
#    ungültiger Wert übergeben wird.

# 3. SCHRITT: Mehrere Testfälle (Normalfall, 0 % Rabatt, 100 % Rabatt,
#    ungültiger Rabatt) absichern.
```