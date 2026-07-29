import sys
import os
import ctypes
import time
import threading
import subprocess
import webview

# 1. Unikalny identyfikator (żeby Windows nie myślał, że to zwykły Python)
if sys.platform == 'win32':
    myappid = 'mojprojekt.focustodo.wersja1'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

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
