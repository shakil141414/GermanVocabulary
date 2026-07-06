# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path

playwright_root = Path.home() / "AppData" / "Local" / "ms-playwright"

datas = [
    ("assets", "assets"),
    ("templates", "templates"),
    ("fonts", "fonts"),
    ("data", "data"),
]

# Bundle Playwright browsers
if playwright_root.exists():
    datas.append((str(playwright_root), "playwright"))

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=[
        "playwright",
        "playwright.sync_api",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="German Vocabulary Manager",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="German Vocabulary Manager",
)