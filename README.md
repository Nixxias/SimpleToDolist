# Focus To-Do

A personal productivity desktop app built with Django and pywebview. Runs as a native-feeling window on Windows — no browser needed.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Django](https://img.shields.io/badge/Django-6.0.3-green)
![pywebview](https://img.shields.io/badge/pywebview-6.1-orange)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

---

## Features

- **Multiple lists** — create as many lists as you need, switch between them via tabs
- **Two list types:**
  - **Checklist** — tasks with done/undone toggle, inline editing, per-task notes & changelog
  - **Note** — freeform text with multiple collapsible sections
- **Drag & drop** — reorder tasks within a list, or drag a task onto another list's tab to move it
- **Note sections** — add, collapse/expand, and reorder sections inside a note list
- **Always-on-top toggle** — lock icon in the header keeps the window above all other apps
- **Auto-save** — notes save automatically as you type
- **Auto backup** — database backed up on every launch, keeps 3 most recent copies
- **Responsive layout** — adapts to any window size
- **Timezone-aware** — timestamps displayed in Europe/Warsaw time

---

## Screenshots

![Checklist view](AppPhoto1.png)
*Checklist with tasks and changelog indicator*

![Task changelog](AppPhoto2.png)
*Per-task notes and changelog panel*

![Responsive layout](AppPhoto3.png)
*Wider window layout*

![Note list with sections](AppPhoto4.png)
*Note list with collapsible sections*

![New list dialog](AppPhoto5.png)
*Creating a new list — choose Checklist or Note type*

---

## Requirements

- Python 3.8 or higher
- pip

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Nixxias/SimpleToDolist.git
cd SimpleToDolist
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run database migrations

```bash
python manage.py migrate
```

---

## Running the App

Double-click **`uruchom.bat`** — the app opens as a desktop window.

Alternatively, run from terminal:

```bash
python start.py
```

The app starts a local Django server in the background and opens it in a pywebview window. Everything runs locally — no internet connection required.

---

## Desktop Shortcut

To launch the app from your desktop without navigating to the folder:

1. Right-click `uruchom.bat` → **Create shortcut**
2. Move the shortcut to your Desktop
3. Right-click the shortcut → **Properties**
4. Click **Change Icon** → browse to `icon/logo.ico` in the project folder
5. Click **OK**

You now have a desktop icon that opens the app directly.

---

## Run on Windows Startup

To have the app launch automatically when Windows starts:

1. Press `Win + R`, type `shell:startup`, press **Enter** — the Startup folder opens
2. Copy your `uruchom.bat` shortcut (or the `.bat` file itself) into that folder
3. The app will now launch automatically every time you log in

> **Tip:** If you want the app to start minimized, edit the shortcut's **Run** property (in Properties → Shortcut tab) to **Minimized**.

---

## Project Structure

```
SimpleToDolist/
├── config/                  # Django project configuration
│   ├── settings.py          # Settings (timezone, database, installed apps)
│   ├── urls.py              # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── todo/                    # Main application
│   ├── models.py            # TodoList, TodoItem, TodoItemUpdate models
│   ├── views.py             # All view logic
│   ├── urls.py              # App URL patterns
│   ├── templates/
│   │   └── todo/
│   │       └── index.html   # Single-page UI (HTML + CSS + JS)
│   ├── migrations/
│   └── admin.py
├── icon/
│   └── logo.ico             # App icon (used by window and shortcuts)
├── backups/                 # Auto-generated DB backups (not tracked in git)
├── manage.py
├── start.py                 # Launches Django server + pywebview window
├── uruchom.bat              # Windows launcher (double-click to run)
├── requirements.txt
└── README.md
```

---

## Security Notes

- The `SECRET_KEY` in `config/settings.py` is for local use only — do not expose this app on a public network.
- `DEBUG = True` is set for local use only.
- The SQLite database (`db.sqlite3`) is excluded from the repository — your personal data stays on your machine.

---

## Troubleshooting

**"python is not recognized"**
Make sure Python is installed and added to your system `PATH`.

**App window doesn't open**
The `start.py` script waits 2 seconds for the server to start. On slower machines, try increasing the `time.sleep(2)` value in `start.py`.

**Port conflict**
If port 8765 is already in use, change the port number in both `start.py` and `uruchom.bat`.

**Always-on-top causes issues**
Click the lock icon again to disable always-on-top before switching to other apps.

**Database recovery**
Backups are saved in the `backups/` folder. To restore, copy the desired `.sqlite3` file to the project root and rename it `db.sqlite3`.

---

## License

Personal and educational use.
