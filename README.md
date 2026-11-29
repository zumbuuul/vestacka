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
domain/
└── models.py
Controllers/
├── rules.py
├── initial_state_factory.py
├── move_generator.py
├── move_validator.py
└── game_end_checker.py
ui/
├── components/
│   ├── board_cell.py
│   ├── board_view.py
│   ├── card.py
│   ├── color_palette.py
│   ├── color_swatch_button.py
│   ├── game_summary.py
│   └── player_row.py
├── pages/
│   ├── game_page.py
│   └── setup_page.py
├── main_window.py
└── styles.py
main.py
```

`GameState` je nepromenljiv snimak stanja. Izabrana boja se validira, ali se
stanje table još ne menja. `MainWindow` povezuje kontrolere i stranice.
