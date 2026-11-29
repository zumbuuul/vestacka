# AI projekat

Početni desktop projekat u Python-u sa PySide6 (Qt Widgets). Projekat koristi
PyCharm-ovo virtuelno okruženje `.venv`.

## Pokretanje u PyCharm-u

Projekat je podešen da koristi interpreter iz `.venv`. Otvori `main.py` i
pokreni ga preko **Run**. Ako PyCharm traži interpreter, izaberi postojeći
projekat interpreter `./.venv/bin/python` (Linux/macOS) ili
`.venv\\Scripts\\python.exe` (Windows).

## Instalacija iz terminala

Python 3.10 ili noviji je potreban. Iz korena projekta pokreni:

### Linux / macOS

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

`main.py` otvara početni prozor sa dugmetom kao primerom povezivanja GUI
kontrole sa Python funkcijom. Glavnu logiku AI modela dodaj u zaseban modul,
pa je pozivaj iz prozora.

## Qt Designer

Uz PySide6 je dostupan Qt Widgets Designer za vizuelno pravljenje forme.
Pokreni `pyside6-designer` iz aktivnog virtuelnog okruženja; alternativno,
izaberi alat iz PyCharm terminala nakon aktiviranja `.venv`.
