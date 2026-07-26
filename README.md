# 🎮 BLACK SHADOW MMORPG

A Python-based 2D MMORPG that you can play instantly or build into a standalone executable!

---

## ⚡ QUICK START (No Setup Needed)

### **Option 1: Play Right Now (Easiest)**

```bash
# 1. Clone the repo
git clone https://github.com/bricesonna/Black-shadow.git
cd Black-shadow
git checkout python-version

# 2. Install (one-time only)
pip install -r requirements.txt

# 3. Play!
python game/main.py
```

**That's it! Game starts in 30 seconds.**

---

### **Option 2: Build as Standalone Executable (Share with Friends)**

**Windows/Mac/Linux:**

```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Build
python build_exe.py

# 3. Find your game
# Windows: dist/BlackShadow.exe
# Mac: dist/BlackShadow.app
# Linux: dist/BlackShadow
```

**Share the executable with anyone - they just double-click to play!**

---

## 🎮 CONTROLS

| Key | Action |
|-----|--------|
| **W/A/S/D** | Move around |
| **Arrow Keys** | Alternative movement |
| **ESC** | Pause game |
| **E** | Interact with NPCs |
| **I** | Inventory (coming soon) |
| **Q** | Quest log (coming soon) |

---

## 📋 FEATURES

✅ **2D World** - Explore a tile-based fantasy world  
✅ **Player Character** - Customizable stats and leveling  
✅ **NPCs** - Interactive characters with dialogue  
✅ **Combat System** - Health, damage, experience  
✅ **Beautiful UI** - Gold-themed HUD with stats bars  
✅ **Pause Menu** - Save and resume gameplay  
✅ **Cross-Platform** - Windows, Mac, Linux  

---

## 🛠️ REQUIREMENTS

- **Python 3.8+** (download from [python.org](https://www.python.org))
- **pip** (comes with Python)
- 200MB disk space

---

## 📦 SYSTEM REQUIREMENTS

| OS | Version | RAM | Disk |
|---|---------|-----|------|
| Windows | 7+ | 256MB | 100MB |
| Mac | 10.9+ | 256MB | 100MB |
| Linux | Any | 256MB | 100MB |

---

## 🚀 DISTRIBUTION

### **Share Your Game**

1. **Build the executable:**
   ```bash
   python build_exe.py
   ```

2. **Zip it:**
   ```bash
   # Windows
   tar -czf BlackShadow.zip dist/
   
   # Mac/Linux
   zip -r BlackShadow.zip dist/
   ```

3. **Share the ZIP file:**
   - Email
   - Discord
   - Google Drive
   - GitHub Releases
   - OneDrive

4. **Players just extract and play!**

---

## 📁 PROJECT STRUCTURE

```
Black-shadow/
├── game/
│   ├── __init__.py
│   ├── main.py              # Start here
│   ├── engine.py            # Game engine
│   ├── config.py            # Settings & colors
│   ├── input_handler.py     # Keyboard/mouse
│   ├── scenes.py            # Menu & gameplay
│   ├── player.py            # Player logic
│   ├── world.py             # World & NPCs
│   └── ui.py                # HUD & buttons
├── build_exe.py             # Build script
├── requirements.txt         # Dependencies
└── README.md                # This file
```

---

## 🔧 CUSTOMIZATION

**Want to modify the game?**

1. Edit files in `game/` folder
2. Test: `python game/main.py`
3. Rebuild: `python build_exe.py`

**Key settings to change:**
- `game/config.py` - Colors, speeds, screen size
- `game/scenes.py` - Add new menus
- `game/world.py` - Add NPCs/terrain
- `game/player.py` - Player stats

---

## 📊 DEVELOPMENT

### **Branch Structure**

- `main` - JavaScript/Three.js version (web-based)
- `python-version` - Python/Pygame version (desktop)

### **Development Setup**

```bash
git checkout python-version
pip install -r requirements.txt

# Make changes, then:
python game/main.py    # Test
python build_exe.py    # Build
```

---

## 🐛 TROUBLESHOOTING

### **"Python not found"**
- Download from [python.org](https://www.python.org)
- Make sure to check "Add Python to PATH"

### **"ModuleNotFoundError: No module named 'pygame'"**
```bash
pip install pygame
```

### **"PyInstaller not found"**
```bash
pip install pyinstaller
```

### **Build is too large**
- File size is normal (~80-100MB)
- Use `--onefile` for single executable
- Remove unused dependencies

### **Game won't start on Mac**
```bash
# Allow the app:
open dist/BlackShadow.app

# Or run from terminal:
./dist/BlackShadow
```

---

## 📈 ROADMAP

- [ ] Add sound & music
- [ ] Implement combat system
- [ ] Create quest system
- [ ] Add inventory management
- [ ] Multiplayer networking
- [ ] Dungeon instances
- [ ] Particle effects
- [ ] Mobile version

---

## 📝 LICENSE

MIT License - Feel free to use and modify!

---

## 🤝 SUPPORT

- **Issues?** Open an issue on GitHub
- **Questions?** Check the README
- **Want to contribute?** Pull requests welcome!

---

## 🎯 NEXT STEPS

### **To Play Now:**
```bash
python game/main.py
```

### **To Share with Friends:**
```bash
python build_exe.py
# Share the dist/ folder
```

### **To Customize:**
Edit files in `game/` folder and rebuild!

---

**Enjoy Black Shadow! 🎮✨**
