# -*- mode: python ; coding: utf-8 -*-
import os

block_cipher = None

# Collect all migration modules
migration_modules = []
migrations_dir = os.path.join('todo', 'migrations')
for f in os.listdir(migrations_dir):
    if f.endswith('.py') and not f.startswith('__'):
        mod = 'todo.migrations.' + f[:-3]
        migration_modules.append(mod)

a = Analysis(
    ['../start.py'],
    pathex=['..'],
    binaries=[],
    datas=[
        ('../todo/templates', 'todo/templates'),
        ('../todo/migrations', 'todo/migrations'),
        ('../icon', 'icon'),
        ('../version.txt', '.'),
    ],
    hiddenimports=[
        # Django
        'django.template.backends.django',
        'django.template.loaders.filesystem',
        'django.template.loaders.app_directories',
        'django.contrib.sessions.backends.db',
        'django.contrib.messages.storage.fallback',
        'django.contrib.messages.storage.session',
        # App
        'todo',
        'todo.models',
        'todo.views',
        'todo.urls',
        'todo.admin',
        'todo.apps',
        'todo.migrations',
        # Config
        'config',
        'config.settings',
        'config.urls',
        'config.wsgi',
        # Waitress
        'waitress',
        'waitress.runner',
        'waitress.task',
        'waitress.channel',
        'waitress.server',
    ] + migration_modules,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['tkinter', 'unittest', 'email', 'html', 'http.server'],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='FocusToDo',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='../icon/logo.ico',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='FocusToDo',
)
