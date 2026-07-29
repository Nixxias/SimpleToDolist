import sys
import os
import ctypes
import time
import threading
import subprocess
import sqlite3
import shutil
import glob
from datetime import datetime
import webview

if sys.platform == 'win32':
    myappid = 'mojprojekt.focustodo.wersja1'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

def backup_database(base_dir):
    db_path = os.path.join(base_dir, 'db.sqlite3')

    if not os.path.exists(db_path):
        return

    # Skip backup if database has no user data
    try:
        conn = sqlite3.connect(db_path)
        count = conn.execute("SELECT COUNT(*) FROM todo_todolist").fetchone()[0]
        conn.close()
        if count == 0:
            return
    except Exception:
        return  # Table doesn't exist yet (fresh install)

    backup_dir = os.path.join(base_dir, 'backups')
    os.makedirs(backup_dir, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = os.path.join(backup_dir, f'db_{timestamp}.sqlite3')
    shutil.copy2(db_path, backup_path)

    # Keep only the 3 most recent backups
    backups = sorted(glob.glob(os.path.join(backup_dir, 'db_*.sqlite3')))
    for old in backups[:-3]:
        os.remove(old)

def force_taskbar_icon():
    time.sleep(1.5)
    hwnd = ctypes.windll.user32.FindWindowW(None, "Focus To-Do")
    if hwnd:
        icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icon', 'logo.ico')
        hicon = ctypes.windll.user32.LoadImageW(0, icon_path, 1, 0, 0, 0x00000010)
        if hicon:
            ctypes.windll.user32.SendMessageW(hwnd, 0x0080, 0, hicon)
            ctypes.windll.user32.SendMessageW(hwnd, 0x0080, 1, hicon)

class Api:
    def __init__(self):
        self._on_top = False

    def _apply_topmost(self, value):
        def _run():
            time.sleep(0.05)
            hwnd = ctypes.windll.user32.FindWindowW(None, "Focus To-Do")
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

def start_app():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    icon_path = os.path.join(base_dir, 'icon', 'logo.ico')

    backup_database(base_dir)

    python_exe = sys.executable.replace('pythonw.exe', 'python.exe')
    server_process = subprocess.Popen(
        [python_exe, 'manage.py', 'runserver', '127.0.0.1:8765', '--noreload'],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=subprocess.CREATE_NO_WINDOW
    )

    time.sleep(2)

    api = Api()

    window = webview.create_window(
        title='Focus To-Do',
        url='http://127.0.0.1:8765/',
        width=850,
        height=700,
        js_api=api
    )

    threading.Thread(target=force_taskbar_icon, daemon=True).start()

    webview.start(icon=icon_path)

    server_process.terminate()

if __name__ == '__main__':
    start_app()
