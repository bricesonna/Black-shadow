import PyInstaller.__main__
import os
import sys

# PyInstaller build script
PyInstaller.__main__.run([
    'game/main.py',
    '--name=BlackShadow',
    '--onefile',
    '--windowed',
    '--add-data=assets:assets',
    '--hidden-import=pygame',
    '--hidden-import=numpy',
    '--collect-all=pygame',
    '--specpath=build',
    '--distpath=dist',
    '--buildpath=build/intermediate',
    '--noconfirm',
])

print("\n✅ Build complete! Executable created in 'dist/' folder")
