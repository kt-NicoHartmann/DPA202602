# Aufgaben Tag 01

1. GitHub-Konto: Erstelle ein neues GitHub-Konto oder melde dich mit deinem bestehenden an.
2. Accountnamen senden: Poste deinen GitHub-Benutzernamen oder schicke ihn an deinen Dozenten.
3. Einladung annehmen: Nimm die Repository-Einladung per E-Mail für https://github.com/kt-NicoHartmann/DPA202602/ an.
4. VS Code verbinden: Verknüpfe VS Code mit deinem GitHub-Account.
5. Repo laden & ausführen: Klone bzw. öffne das Repository in VS Code und führe die Inhalte aus.
6. Erstelle einen Ordner mit Deinem namen und einer .ipynb Datei.
7. Füge dort eine md und eine python Zelle hinzu. (jeweils mit Inhalten wie Test oder print("test"))
8. führe ```git add .```, ```git commit -m "Deine Nachricht"``` und ```git push``` aus. U.U git pull ausführen, sollte push nicht gehen, danach erneut probieren.


# Häufige Probleme:
- Wenn Nutzername und Email nicht stimmen:
	
	```git config --global user.name [USERNAME]```
	
	```git config --global user.email "your-email@example.com"```
 	
	Danach erneut probieren

- Wenn git in der Konsole nicht erkannt wird:

	```$env:Path += ";$env:LOCALAPPDATA\Programs\Git\cmd"``` (In der PowerShell im VSCODE)
	
	VSCode danach neustarten



 

 