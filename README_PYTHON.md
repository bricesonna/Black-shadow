# Black Shadow MMORPG - Python Version

A 2D isometric-style MMORPG built with Python and Pygame, packaged as a standalone executable.

## Features

- **2D World Exploration** - Tile-based world with grid system
- **Player Character** - Movement, stats, and leveling system
- **NPCs** - Patrol and interact with non-player characters
- **Combat Ready** - Health, mana, experience, and leveling
- **Beautiful UI** - HUD with stats, controls, and pause menu
- **Single Executable** - Package as standalone .exe or .app
- **Cross-Platform** - Windows, Mac, Linux support

## Quick Start

### Run from Source

```bash
git clone https://github.com/bricesonna/Black-shadow.git
cd Black-shadow
git checkout python-version
pip install -r requirements.txt
python game/main.py
```

### Build Standalone Executable

```bash
pip install pyinstaller
python build_exe.py
```

Then:
- **Windows**: `dist/BlackShadow.exe`
- **Mac**: `dist/BlackShadow.app`
- **Linux**: `./dist/BlackShadow`

## Distribution

1. Build: `python build_exe.py`
2. Zip: `zip -r BlackShadow.zip dist/`
3. Share the ZIP file!

## Controls

- **WASD** or **Arrows** - Move
- **E** - Interact
- **I** - Inventory
- **Q** - Quests
- **ESC** - Pause

## System Requirements

- Windows 7+, Mac 10.9+, or Linux
- 256MB RAM
- 100MB disk space

## Next Steps

- [ ] Add sound and music
- [ ] Implement combat
- [ ] Create quests
- [ ] Build multiplayer
- [ ] Add more NPCs
- [ ] Create dungeons

## License

MIT License
