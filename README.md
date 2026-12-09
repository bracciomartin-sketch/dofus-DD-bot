# ToyElevage – Dofus dragodinde breeding bot

ToyElevage automates mount (dragodinde, "DD") breeding in **Dofus**. It works only from the screen: it finds the game's interface with image recognition (pyautogui + OpenCV), reads the serenity value with OCR (Tesseract), and clicks and types like a player would. It doesn't read the game's memory or network traffic.

A small PyQt5 window lets you set up the screen positions, check that everything is detected, choose the breeding steps and start the cycle.

> ⚠️ Automating gameplay is against Ankama's Terms of Use and can get an account banned. This repository is kept as a personal programming project.

---

## Features

- **Breeding cycle**: raises or lowers serenity, then levels up *Amour*, *Endurance*, *Maturité* and *Énergie* for males and females, and breeds fertile mounts.
- **Paddock and stable management**: filters the stable and paddock lists (e.g. *Sérénité positive* + *Besoin d'amour* + *Monture mâle*) and moves mounts between stable, paddock and inventory.
- **Breeding items**: puts down and picks up Foudroyeur, Dragofesse, Baffeur, Caresseur, Mangeoire and Abreuvoir, and checks their durability with OCR.
- **Serenity reading**: reads the serenity number with Tesseract so it knows when to stop.
- **Emotes** (optional): makes the character use emotes so the mounts keep moving.
- **Setup assistant**: captures all the image templates automatically, or lets you click points and draw zones by hand.
- **Test window**: checks every click point, image and zone before a real run.

## Project structure

```
dofus-dd-bot/
├── main.py              # Entry point: python main.py
├── requirements.txt
├── src/                 # Python modules
│   ├── GUI.py           # PyQt5 windows (main, init, manual init, test, advanced options)
│   ├── cycledd.py       # Breeding steps (etape1 … etape12) and UP_/DOWN_ routines
│   ├── enclos.py        # Paddock/stable actions: filters, moving mounts, serenity OCR, breeding
│   ├── objets.py        # Put down / pick up / check breeding items
│   ├── initiate.py      # Automatic capture and cutting of image templates
│   ├── coordonnees.py   # Read/write the config files
│   ├── test.py          # Back end of the Test window
│   ├── paths.py         # Folder layout (images/, ui/, config/) used by every module
│   ├── dd1.py           # Older version of the breeding cycle (not used by the GUI)
│   ├── widgetgui.py     # Qt tab-widget experiment (not used)
│   └── Info.py          # Unfinished stub (not used, doesn't run)
├── ui/                  # Qt Designer windows (.ui)
├── images/              # Image templates used for on-screen detection
├── config/              # Screen coordinates and options
│   ├── coord.txt        # Click points (buttons, arrows, door, stable/paddock slots …)
│   ├── zones.txt        # Screen zones to search in: x, y, width, height
│   ├── objets.txt       # The 9 drop positions for breeding items in the paddock
│   ├── options.txt      # Run options (see below)
│   └── options1.txt     # Older options file (not used)
└── docs/
    └── TO_DO.txt
```

## Requirements

- **Windows**, with Dofus running in a window at a fixed resolution. The coordinates in `config/` were made for **1920×1080**. Another resolution needs a new setup.
- Dofus in **French**: the templates are crops of the French interface text ("Monture mâle", "Besoin d'amour" …).
- **Python 3.10**
- **Tesseract OCR**, installed in `C:\Program Files (x86)\Tesseract-OCR\` (that path is in `GUI.py`, `enclos.py`, `objets.py` and `test.py`).

```bash
pip install -r requirements.txt
```

## Usage

1. Log in, stand your character **in front of the paddock door**, and close all game windows. Leave the inventory closed, but on the *Consommables* tab.
2. Put the breeding items in your inventory **in this order**: Foudroyeur, Dragofesse, Baffeur, Caresseur, Mangeoire, Abreuvoir.
3. Start the bot from the project folder:
   ```bash
   python main.py
   ```
4. **Init** (first time, or after a resolution change):
   - *Automatique*: opens the paddock and inventory, takes screenshots of the filter list and the items, and cuts them into the templates in `images/`. The paddock filter must be on *Tous types*.
   - *Manuel*: pick a point, zone, image or item position from the lists, then click or drag on the screen to save it to `config/`.
5. **Test**: checks the click points, image detection and zones, and tries putting down and picking up items.
6. **Options avancées**: tick the breeding steps to run.
7. Set the options in the main window, then press **Start**.

### Options (`config/options.txt`)

| Key | Meaning |
|---|---|
| `Enclos` | Paddock to use |
| `Objet` | Item strength (10 … 200) |
| `Nmb objets` | Number of items to put down (5 or 6) |
| `Generation` | Mount generation (1 … 10) |
| `Delay mach` | Base delay between actions, in ms (higher = slower, safer on a slow PC) |
| `Nmb couples` | Number of couples to breed |
| `Confidence` | Image-match confidence, in % (pyautogui `confidence`) |
| `Emotes` | Use emotes to move the mounts (1 = yes) |

## Breeding steps

The steps are chosen in *Options avancées* and run in order:

"Item put down" shows what the code places in the paddock in its current state. A dash means that call is commented out, so the item has to be there already.

| # | Checkbox | What it does | Item put down |
|---|---|---|---|
| 1 | Up M > Am | Raise male serenity (to then level Amour) | — (Caresseur) |
| 2 | Down F > En | Lower female serenity (to then level Endurance) | — (Baffeur) |
| 3 | Up Am M | Level up male Amour | Dragofesse |
| 4 | Up En F | Level up female Endurance | Foudroyeur |
| 5 | Down M > Mat | Bring male serenity to the Maturité range | Baffeur |
| 6 | Up F > Mat | Bring female serenity to the Maturité range | Caresseur |
| 7 | Up Mat M | Level up male Maturité | — (Abreuvoir) |
| 8 | Up Mat F | Level up female Maturité | — (Abreuvoir) |
| 9 | Up Eng M | Level up male Énergie | Mangeoire |
| 10 | Up Eng F | Level up female Énergie | — (Mangeoire) |
| 11 | Down M > End | Lower male serenity (to then level Endurance) | Baffeur |
| 12 | Up F > Am | Raise female serenity (to then level Amour) | Caresseur |

## How the paths work

All modules build their file paths with `src/paths.py`:

```python
from paths import img_path, ui_path, cfg_path
img_path("Monture male.png")   # -> images/Monture male.png
```

`paths.py` sets the working directory to the project root, so the bot works however it's started. The paths are kept relative on purpose: OpenCV can't open absolute Windows paths containing accents (e.g. `D:\Ingénieur\…`).

Screenshots taken while the bot runs (`images/zone_*.png`, `images/Zone verif objets*.png`, `images/seren.png` …) are git-ignored.

## Known issues

These come from the original code and haven't been fixed yet:

- **Steps 13–14**: the GUI can call `etape13()` and `etape14()`, but they don't exist in `cycledd.py`. Ticking those boxes stops the run with an error.
- **Step 1**: the serenity routine is commented out. The step only closes the interface and picks up the items.
- **Step 4**: it's labelled *Up Endurance F* but calls `UP_AMOUR("Monture femelle")`.
- **Pause**: the button does nothing yet.
- **Template names**: a few have different capitals than the files (`'DD anonyme.png'` vs `DD Anonyme.png`, `"Tous Types.png"` vs `Tous types.png`). That works on Windows but would break on Linux or macOS.

## History

The bot was developed in 2022–2023 under several names: **autoclick** (v2–v4) → **EasyParchos** → **ToyElevage** (V3) → **ToyElevage Final** (this version, February 2023, window title "ToyElevage V5").
