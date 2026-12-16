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