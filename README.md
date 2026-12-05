# DRG Save Editor
![Static Badge](https://img.shields.io/badge/Python-3.11.4-yellow?logo=python&logoColor=yellow&labelColor=blue)
![Static Badge](https://img.shields.io/badge/PyQt6-6.5.2-blue)
![Static Badge](https://img.shields.io/badge/DRG_Season-7-%23ff9c00)
![Static Badge](https://img.shields.io/badge/Platform-Windows-green)

Deep Rock Galactic Save Editor is a tool for editing save files of the game Deep Rock Galactic. It is written in Python and uses PyQt6 for the GUI.

This is a fork of [WayneYellow/Deep-Rock-Galactic-Save-Editor](https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor), updated for Season 7 (see [Changes in this fork](#changes-in-this-fork)).

## Features
- Edit resources, credits and perk points
- Edit season progress (season level, XP and scrip). The current season is detected automatically from the save file, including Season 7
- Edit dwarf level, XP and promotions
- Unlock overclocks one by one or all at once ("Unlock all OCs"): all 182 weapon overclocks up to Season 7, with icons
- Add your own overclocks, e.g. from future updates (see [Custom overclocks](#custom-overclocks))
- Remove the "main save" mark from a save file (see [Main save flag](#main-save-flag))
- Automatic backup of the opened save file

## Quick setup
### 1. Release executable (recommended)
No Python needed.
- Download the newest .zip file from the [releases](https://github.com/OSCH04/Deep-Rock-Galactic-Save-Editor/releases)
- Extract the whole .zip file
- Run `Deep-Rock-Galactic-Save-Editor.exe` in the extracted folder (keep the `_internal` folder next to it)
- To add [custom overclocks](#custom-overclocks), put `custom_guids.json` next to the exe.
- Windows SmartScreen or single virus scanners may warn about the exe because it is not code signed
  (see [Virus scanner warnings](#virus-scanner-warnings)).
- for usage guide, see [Usage](#usage)

### 2. Running the source code
You need Python 3.9 or newer and git.
- clone the repository
```bash
git clone https://github.com/OSCH04/Deep-Rock-Galactic-Save-Editor.git
```
- switch to the directory
```bash
cd Deep-Rock-Galactic-Save-Editor
```
- install dependencies
```bash
pip install -r requirements.txt
```
- run main.py
```bash
python src/main.py
```
- you should be able to use it now, for usage guide, see [Usage](#usage)

The executable on the [original releases page](https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor/releases) (Deep-Rock-Galactic-Save-Editor-1.0.2.exe) is an older version for Season 4 and does **not** contain the changes of this fork.

## Usage
### 1. Select save file
- Click the "open file" button and select the save file you want to edit. The editor will automatically open the folder where the save file is located. If not, the save file is usually located at your steam game folder, the path should be something like this:
```
~\Steam\steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames
```
- Close the game before editing the save file.
- Once you select the save file, the editor will automatically backup the save file to the same folder. The backup file will be named as extension of .old, for example, if your save file is named "save.sav", the backup file will be named "save.sav.old". You can restore the backup file by renaming it to "save.sav".
![start page](assets/image.png)
### 2. Edit save file
- use the editor to edit the save file
![editor](assets/image-1.png)
### 3. Save changes
- Once you finish editing, click the "save" button to save the changes.

## Season progress
The season page shows which season was found in the save file, e.g. "SEASON 7". The editor finds the
season entries in the save file by their layout, so a season whose GUID is not listed in
`src/definitions.py` (`SEASON_GUIDS`) yet is still detected (it is treated as the newest season).
If the save contains no data for the current season yet, start the game once and reopen the save file;
until then the season fields are disabled and season values are not written.

## Overclocks
- Each overclock on the dwarf pages has a lock button. Unlocking an overclock adds it as an
  unforged schematic, it then has to be forged in the game.
- The "Unlock all OCs" button at the bottom unlocks every overclock that is not unlocked yet
  (all classes, including overclocks from `custom_guids.json`). Forged overclocks stay as they are.
  Like the lock buttons it only changes the editor: click "save" to write it, "Reset" to undo it.
- The list of overclocks (`src/guids.json`) was read from the Season 7 game files
  (`FSD-WindowsNoEditor.pak`): 182 weapon overclocks with GUID, weapon, name and forge cost.
- Four overclocks exist in the game files but are not in any overclock bank (Dragonfire Shells,
  Turret Arc, Corroded Battery, Shield Overload Charger). They have no schematic that could be
  unlocked, so they are not included.
- The GUID that used to belong to "Turret Arc" now belongs to "Micro-Conductor Add-On".

### Custom overclocks
Overclocks that are added in later updates can be added in a file called `custom_guids.json` next to
`guids.json`. Copy `src/custom_guids.example.json`, rename it to `custom_guids.json` and add one entry
per overclock:
```json
{
    "0123456789ABCDEF0123456789ABCDEF": {
        "class": "Driller",
        "weapon": "Subata 120",
        "name": "Example Overclock"
    }
}
```
- the key is the overclock's 32 digit GUID as stored in the save file (dashes are allowed).
  It is the GUID of the overclock's schematic, not of the upgrade. It can be read from the game files
  (e.g. with FModel); the editor cannot guess it.
- `class` must be `Engineer`, `Driller`, `Gunner` or `Scout`, `cost` is optional.
- the overclocks then show up on the dwarf page with a generic icon and can be unlocked like any other overclock.
- invalid entries and overclocks that are already in `guids.json` are skipped and listed in a warning when the editor starts.

## Main save flag
When a save file is opened, the editor looks for on/off properties (BoolProperty) in the save
whose name contains "Main". If one is found, a "MAIN SAVE" checkbox is shown at the bottom left.
Uncheck it and save to no longer mark the save as main save; only that single value is changed.
If the save does not contain such a property, the editor shows "No "main save" flag found" and does
not change anything.

## Virus scanner warnings
Programs built with PyInstaller are sometimes flagged by single virus scanners, mostly by machine
learning heuristics (e.g. Microsoft `Program:Win32/Wacapew.C!ml`). These are false positives. To keep
them low, the exe is built as a folder (not as a self-extracting single file), with a self-compiled
PyInstaller bootloader and Windows version information.

Every release file is built by GitHub Actions directly from this repository, and GitHub signs a
build provenance attestation for it. With the [GitHub CLI](https://cli.github.com/) you can check
that a downloaded file was built from this repository:
```bash
gh attestation verify Deep-Rock-Galactic-Save-Editor-1.7.1.zip --repo OSCH04/Deep-Rock-Galactic-Save-Editor
```
A false positive can be reported to the vendor, for Microsoft Defender at
https://www.microsoft.com/en-us/wdsi/filesubmission.

## Building the exe
The workflow `.github/workflows/build-windows.yml` builds the exe with PyInstaller on Windows,
starts it once with `--self-test` (checks that all overclocks and icons are bundled) and uploads a zip
(program folder with the exe, `custom_guids.example.json`, README, LICENSE):
- every push to `main` or a `claude/...` branch: the zip is attached to the workflow run
  (Actions tab → run → Artifacts)
- pushing a version tag like `1.7.0` (major.season.hotfix): additionally the zip is attached to the GitHub release of that tag (the release is created if it does not exist yet)

To build locally on Windows:
```bash
pip install -r requirements.txt pyinstaller
```
```bash
cd src
```
```bash
pyinstaller --noconfirm --clean --onedir --windowed --noupx --name Deep-Rock-Galactic-Save-Editor --icon app.ico --add-data "guids.json;." main.py
```

## For developers
- Icons are compiled into Qt resource modules. `src/rc_icons.py` contains the original icons,
  `src/rc_icons_extra.py` the overclock icons added later (`res/overclock_icons_extra.qrc`).
  `res/icons.qrc` no longer matches `src/rc_icons.py`, so do not regenerate `rc_icons.py` from it.
- To add icons, put them into `res/overclock_icons` (named `<Overclock name> <Class>.png`, 200x200),
  add them to `res/overclock_icons_extra.qrc` and recompile it:
```bash
cd res
```
```bash
pyside6-rcc -g python overclock_icons_extra.qrc -o ../src/rc_icons_extra.py
```
  then replace `from PySide6 import QtCore` with `from PyQt6 import QtCore` in `src/rc_icons_extra.py`.

## Changes in this fork
- Season 5, 6 and 7 support with automatic season detection
- Season values are only written if the season entry exists (previously a missing entry corrupted the save)
- 34 additional overclocks (182 in total) with icons, corrected forge costs
- Custom overclocks via `custom_guids.json`
- "Unlock all OCs" button
- "Main save" flag checkbox
- Windows exe built automatically by GitHub Actions

## Known issues
- Season 7 detection, the main save flag and the new overclocks were tested with generated test
  data, not yet with a real Season 7 save file. Always keep the `.old` backup.
- In the original repository it was reported that the game may reset or ignore edited save files
  ([issue#3](https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor/issues/3)).

If you encounter any issues, please report it in the [issues](https://github.com/OSCH04/Deep-Rock-Galactic-Save-Editor/issues)

## License
[MIT](https://choosealicense.com/licenses/mit/)
