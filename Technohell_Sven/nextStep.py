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