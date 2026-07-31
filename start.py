import sys
import os
import ctypes
import time
import threading
import sqlite3
import shutil
import glob
import json
import urllib.request
import tempfile
import subprocess
from datetime import datetime

if sys.platform == 'win32':
    myappid = 'mojprojekt.focustodo.wersja1'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

# --- Paths ---
IS_FROZEN = getattr(sys, 'frozen', False)

if IS_FROZEN:
    BASE_DIR = os.path.dirname(sys.executable)
    DATA_DIR  = getattr(sys, '_MEIPASS', BASE_DIR)
    APP_DATA_DIR = os.path.join(
        os.environ.get('LOCALAPPDATA', os.path.expanduser('~')), 'FocusToDo'
    )
    os.makedirs(APP_DATA_DIR, exist_ok=True)
    DB_PATH = os.path.join(APP_DATA_DIR, 'db.sqlite3')
    os.environ['FOCUSTODO_DB_PATH'] = DB_PATH
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_DIR  = BASE_DIR
    APP_DATA_DIR = BASE_DIR
    DB_PATH = os.path.join(BASE_DIR, 'db.sqlite3')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import webview

# --- Version ---
VERSION_FILE  = os.path.join(DATA_DIR, 'version.txt')
GITHUB_REPO   = 'Nixxias/SimpleToDolist'

def get_current_version():
    try:
        with open(VERSION_FILE) as f:
            return f.read().strip()
    except Exception:
        return '0.0.0'

def _parse_version(v):
    try:
        return tuple(int(x) for x in v.lstrip('v').split('.'))
    except Exception:
        return (0, 0, 0)


# --- Backup ---
def backup_database():
    if not os.path.exists(DB_PATH):
        return
    try:
        conn = sqlite3.connect(DB_PATH)
        count = conn.execute("SELECT COUNT(*) FROM todo_todolist").fetchone()[0]
        conn.close()
        if count == 0:
            return
    except Exception:
        return

    backup_dir = os.path.join(APP_DATA_DIR, 'backups')
    os.makedirs(backup_dir, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    shutil.copy2(DB_PATH, os.path.join(backup_dir, f'db_{timestamp}.sqlite3'))

    backups = sorted(glob.glob(os.path.join(backup_dir, 'db_*.sqlite3')))
    for old in backups[:-3]:
        os.remove(old)


# --- Django server (waitress) ---
_server_ready = threading.Event()

def _run_django():
    from django.core.management import call_command
    call_command('migrate', '--run-syncdb', verbosity=0)
    _server_ready.set()
    from waitress import serve
    from config.wsgi import application
    serve(application, host='127.0.0.1', port=8765, threads=4)


# --- Update checker (background) ---
def _check_updates(api):
    try:
        url = f'https://api.github.com/repos/{GITHUB_REPO}/releases/latest'
        req = urllib.request.Request(url, headers={'User-Agent': 'FocusToDo-App'})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read())
        latest = data['tag_name'].lstrip('v')
        current = get_current_version()
        if _parse_version(latest) > _parse_version(current):
            download_url = None
            for asset in data.get('assets', []):
                if asset['name'].lower().endswith('.exe'):
                    download_url = asset['browser_download_url']
                    break
            api._update_info = {
                'available': True,
                'version': latest,
                'download_url': download_url,
            }
        else:
            api._update_info = {'available': False}
    except Exception:
        api._update_info = {'available': False}


# --- pywebview API ---
class Api:
    def __init__(self):
        self._on_top = False
        self._update_info = None

    # Update
    def check_update(self):
        return self._update_info

    def do_update(self, download_url):
        if not download_url:
            return {'error': 'Brak URL'}
        try:
            tmp = os.path.join(tempfile.gettempdir(), 'FocusToDo_Update.exe')

            def _progress(count, block_size, total_size):
                if total_size > 0 and webview.windows:
                    pct = min(int(count * block_size * 100 / total_size), 99)
                    webview.windows[0].evaluate_js(f'setUpdateProgress({pct});')

            urllib.request.urlretrieve(download_url, tmp, _progress)
            subprocess.Popen([tmp, '/SILENT', '/CLOSEAPPLICATIONS'])
            time.sleep(1)
            if webview.windows:
                webview.windows[0].destroy()
        except Exception as e:
            return {'error': str(e)}

    # Pin window
    def _apply_topmost(self, value):
        def _run():
            time.sleep(0.05)
            hwnd = ctypes.windll.user32.FindWindowW(None, 'Focus To-Do')
            if hwnd:
                target = ctypes.c_void_p(-1) if value else ctypes.c_void_p(-2)
                ctypes.windll.user32.SetWindowPos(hwnd, target, 0, 0, 0, 0, 0x0002 | 0x0001)
        threading.Thread(target=_run, daemon=True).start()

    def set_on_top(self, value):
        self._on_top = bool(value)
        self._apply_topmost(self._on_top)
        return self._on_top

    def toggle_on_top(self):
        return self.set_on_top(not self._on_top)


def _force_taskbar_icon():
    time.sleep(1.5)
    hwnd = ctypes.windll.user32.FindWindowW(None, 'Focus To-Do')
    if hwnd:
        icon_path = os.path.join(DATA_DIR, 'icon', 'logo.ico')
        hicon = ctypes.windll.user32.LoadImageW(0, icon_path, 1, 0, 0, 0x00000010)
        if hicon:
            ctypes.windll.user32.SendMessageW(hwnd, 0x0080, 0, hicon)
            ctypes.windll.user32.SendMessageW(hwnd, 0x0080, 1, hicon)


def start_app():
    backup_database()

    threading.Thread(target=_run_django, daemon=True).start()
    _server_ready.wait(timeout=30)

    api = Api()
    threading.Thread(target=_check_updates, args=(api,), daemon=True).start()

    webview.create_window(
        title='Focus To-Do',
        url='http://127.0.0.1:8765/',
        width=850,
        height=700,
        js_api=api,
    )

    threading.Thread(target=_force_taskbar_icon, daemon=True).start()

    icon_path = os.path.join(DATA_DIR, 'icon', 'logo.ico')
    webview.start(icon=icon_path)


if __name__ == '__main__':
    start_app()
