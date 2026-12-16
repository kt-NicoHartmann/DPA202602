# Aufgaben Tag 05
0. Erstelle deine Lösung innerhalb deines Ordners unseres Repos und pushe sie in den main branch, sobald du fertig bist (oder kurz vor Feierabend).

    [LINK ZUM REPO](https://github.com/kt-NicoHartmann/DPA202602/)
    
    Deine Lösung sollte ein Jupyter-Notebook sein (Endung .ipynb). Kopiere die Aufgabenstellung in einer MarkDown-Zelle und den gegebenen Code, sowie deine Lösung in eine Python-Zelle.

---

### Fallstudie 1: Analyse- und Prozessziele sowie Rollen im Projekt
Ein Handelsunternehmen möchte herausfinden, warum die Bearbeitung von Retouren aktuell lange dauert, und anschließend eine Prognose erstellen, welche Rücksendungen voraussichtlich geprüft werden müssen. Dafür arbeiten Fachbereich, Data Engineer, Data Analyst und Data Scientist zusammen.

1. Welche Analyseziele (deskriptiv, diagnostisch, prädiktiv, präskriptiv) und welche Prozessziele lassen sich in diesem Szenario voneinander abgrenzen?
2. Welche Aufgaben und Ergebnisse übernehmen in diesem Projekt jeweils der Fachbereich, der Data Engineer, der Data Analyst und der Data Scientist?
3. Welche Datenbasis wird für die Prozessanalyse benötigt und welche Erkenntnisse liefert sie im Unterschied zu einer reinen Datenanalyse?

---

### Fallstudie 2: Vorgehensmodell wählen und iterativ steuern (CRISP-DM vs. DMAIC)
In einem Projekt soll zunächst die hohe Fehlerquote bei der Erfassung von Kundenaufträgen gesenkt werden (DMAIC). Parallel plant das Team ein Modell zur Vorhersage von Zahlungsausfällen (CRISP-DM). Während der Auswertung stellt sich heraus, dass ein wichtiges Merkmal in den Daten falsch codiert wurde.

1. Warum passt für die Senkung der Fehlerquote bei der Auftragserfassung eher DMAIC und für das Prognosemodell zu Zahlungsausfällen eher CRISP-DM?
2. In welche Phase muss das Team zurückspringen, wenn während der Modellierung oder Analyse ein Fehler in der Datenaufbereitung auffällt, und warum sind solche Rücksprünge normal?
3. Welche konkreten Ergebnisse bzw. Werkzeuge entstehen in den jeweiligen Phasen beider Modelle (z. B. bei Define/Measure/Analyze/Improve/Control bzw. Business Understanding bis Deployment)?

---

### Fallstudie 3: Projektstruktur, Dateinamen und Dokumentation festlegen
Ein Team startet ein neues Analyseprojekt mit mehreren Beteiligten. Bisher gab es im Ordner Chaos mit Dateien wie `Umsatz final NEU (2).csv`, überschriebenen Rohdaten und unklaren Berechnungen in Notebooks.

1. Wie sollte die Ordnerstruktur des Projekts aufgebaut sein und wie werden Rohdaten (`data/raw/`) von bereinigten Daten (`data/processed/`) abgegrenzt?
2. Welche Regeln gelten für aussagekräftige Dateinamen, Datumsangaben und Versionierung statt Bezeichnungen wie `final_v2`?
3. Welche Dokumente und Code-Dokumentationen (z. B. `README.md`, Docstrings, Datenbeschreibung, Abschlussbericht) werden wann im Projektverlauf benötigt und welchen Zweck erfüllen sie?

---

### Fallstudie 4: Datenqualität, Messgüte, Ethik und Datenschutz prüfen
Für eine Kunden- und Umsatzanalyse liegt eine Tabelle mit fehlenden Werten, doppelten Einträgen, veralteten Datensätzen, unterschiedlichen Formaten sowie Ausreißern vor. Zusätzlich enthält der Datensatz personenbezogene Angaben und soll als Grundlage für geschäftliche Entscheidungen dienen.

1. Welche der fünf Gütekriterien von Daten (Vollständigkeit, Richtigkeit, Konsistenz, Aktualität, Eindeutigkeit) sind hier betroffen und wie lassen sich fehlende Werte sowie Ausreißer (z. B. mit Median oder IQR-Regel) nachvollziehbar behandeln?
2. Wie unterscheiden sich Objektivität, Reliabilität und Validität bei Messungen anhand eines konkreten Beispiels?
3. Welche Grundsätze der guten wissenschaftlichen Praxis (inkl. Reproduzierbarkeit mit festem Seed) und des Datenschutzes (DSGVO: Rechtmäßigkeit, Zweckbindung, Datenminimierung, Speicherbegrenzung) müssen beachtet werden?
4. Welche ethischen Risiken (z. B. Bias, irreführende Diagramme, Rückschlüsse auf Einzelpersonen) können bei der Auswertung und Präsentation entstehen und wie wirken Transparenz, Fairness und Verantwortung ihnen entgegen?
```[cite: 1]