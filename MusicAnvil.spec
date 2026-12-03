# -*- mode: python ; coding: utf-8 -*-
# Build from the project venv, never from a base/Anaconda interpreter (that bundled ~630 MB
# of MKL into a 247 MB exe):  .venv\Scripts\python -m PyInstaller MusicAnvil.spec --noconfirm
import os

a = Analysis(
    [os.path.join(SPECPATH, 'musicanvil', 'MusicAnvil_GUI.py')],
    # The repository root on the path, so the GUI's `from musicanvil import ...` resolves
    # to the package and ma_utils runs as musicanvil.ma_utils.
    pathex=[SPECPATH],
    binaries=[],
    # ma_utils.load_config() reads MusicAnvil.json from its own directory at import time,
    # so it must sit under musicanvil/ inside the bundle (D_0006).
    datas=[(os.path.join(SPECPATH, 'musicanvil', 'MusicAnvil.json'), 'musicanvil')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='MusicAnvil',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
