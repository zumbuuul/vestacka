# Borba za teritoriju

PySide6 desktop aplikacija za prvu fazu projekta.

## Pokretanje

U PyCharm-u otvori `main.py` i izaberi **Run**. Interpreter treba da bude
projekat virtuelno okruženje `.venv`.

Terminal, Linux/macOS:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Terminal, Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## Podešavanje i početak igre

Izaberi režim, boju igrača koji prvi igra, `N` (2–30) i `K` (2–15), pa klikni
**Započni igru**. U PvC režimu P1/crni je čovek, a P2/beli računar; izbor
belog znači da računar počinje. U PvP režimu su oba igrača ljudi.

Početna tabla se generiše nasumično. Paleta prikazuje dozvoljene boje; klik na
dozvoljenu boju je zabeležen kao izbor, ali još ne menja tablu. Promena stanja
nakon poteza pripada narednoj fazi projekta.

## GUI struktura

```text
ui/
├── components/   # Card, BoardCell, BoardView, ColorPalette, ColorSwatchButton,
│                 # GameSummary, PlayerRow
├── pages/        # SetupPage, GamePage
├── main_window.py
└── styles.py
```

Stranice se sklapaju od reusable komponenti, a `main.py` pokreće aplikaciju.
