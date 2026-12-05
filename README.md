# DRG Save Editor
![Static Badge](https://img.shields.io/badge/Python-3.11.4-yellow?logo=python&logoColor=yellow&labelColor=blue)
![Static Badge](https://img.shields.io/badge/PyQt6-6.5.2-blue)
![Static Badge](https://img.shields.io/badge/DRG_Season-7-%23ff9c00)
![Static Badge](https://img.shields.io/badge/Platform-Windows-green)

Deep Rock Galactic Save Editor is a tool for editing save files of the game Deep Rock Galactic. It is written in Python and uses PyQt6 for the GUI. 
## Features
- Edit resources
- Edit season progress (Season 7; the current season is detected automatically from the save file)
- Edit credits
- Edit perk points
- Edit dwarf level
- Unlock Overclocks one by one (lock button next to each overclock on the dwarf pages), all 182 weapon overclocks up to Season 7
- Add your own overclocks, e.g. from future seasons (see [Custom overclocks](#custom-overclocks))
- Remove the "main save" mark from a save file (checkbox at the bottom left)
- Automatically backup

## Quick setup
Two setup methods are provided:
### 1. release executable(recommended):
This is a quick and easy way to use the editor. Good for users who don't have Python installed.
- Download the .zip file from the [releases](https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor/releases)
- Extract the .zip file
- Run the .exe file (Deep-Rock-Galactic-Save-Editor-1.0.2.exe)
- you should be able to use it now, for usage guide, see [Usage](#usage)

### 2. running source code:
If you have python(>=3.7) and git installed on your computer, you can run the source code directly by following commands:
- clone the repository
```bash
git clone https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor.git
```
- install dependencies
```bash
pip install -r requirements.txt
```
- switch to the directory
```bash
cd ./src
```
- run the mian.py
```bash
python main.py
```
- you should be able to use it now, for usage guide, see [Usage](#usage)

## Usage
### 1. Select save file
- Click the "open file" button and select the save file you want to edit. The editor will automatically open the folder where the save file is located. If not, the save file is usually located at your steam game folder, the path should be something like this:
```
~\Steam\steamapps\common\Deep Rock Galactic\FSD\Saved\SaveGames
```
- Once you select the save file, the editor will automatically backup the save file to the same folder. The backup file will be named as extension of .old, for example, if your save file is named "save.sav", the backup file will be named "save.sav.old". You can restore the backup file by renaming it to "save.sav".
![start page](assets/image.png)
### 2. Edit save file
- use the editor to edit the save file
![editor](assets/image-1.png)
### 3. Save changes
- Once you finish editing, click the "save" button to save the changes.

## Custom overclocks
The editor only knows the overclocks listed in `src/guids.json` (182 weapon overclocks, read from the
Season 7 game files). Overclocks that are added in later updates can be added in a file called `custom_guids.json` next to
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
  It can be read from the game files (e.g. with FModel); the editor cannot guess it.
- `class` must be `Engineer`, `Driller`, `Gunner` or `Scout`, `cost` is optional.
- the overclocks then show up on the dwarf page with a generic icon and can be unlocked like any other overclock.
- invalid entries are skipped and listed in a warning when the editor starts.

## Main save flag
When a save file is opened, the editor looks for on/off properties (BoolProperty) in the save
whose name contains "Main". If one is found, a "MAIN SAVE" checkbox is shown at the bottom left.
Uncheck it and save to no longer mark the save as main save. If the save does not contain such a
property, the editor shows "No "main save" flag found" and does not change anything.

## Known issues
- 2024/06/12:The game seems to have changed some of the backup mechanics, therefore the modifier is currently unavailable. [issue#3](https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor/issues/3)

If you encounter any issues, please report it in the [issues](https://github.com/WayneYellow/Deep-Rock-Galactic-Save-Editor/issues)

## License
[MIT](https://choosealicense.com/licenses/mit/)
