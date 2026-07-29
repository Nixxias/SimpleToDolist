# ToDoList - Django Web Application

A simple and intuitive web-based Todo List application built with Django 6.0.3. Manage your tasks efficiently with a clean web interface.

## 🚀 Features

- ✅ Add new todo tasks
- ✏️ Edit existing tasks
- 🗑️ Delete completed tasks
- 📱 Web-based interface accessible from any browser
- 🏠 Desktop shortcut support for quick access

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** (Download from [python.org](https://www.python.org/downloads/))
- **pip** (Python package installer - usually comes with Python)

## 🛠️ Installation Instructions

### Step 1: Download the Project
1. Download this project or clone it from GitHub
2. Extract the files to your desired location (e.g., `C:\Projects\ToDoList`)

### Step 2: Set up Python Virtual Environment
1. Open **Command Prompt** or **Terminal**
2. Navigate to the project folder:
   ```bash
   cd "C:\Projects\ToDoList"
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
4. Activate the virtual environment:
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure the Secret Key
1. Open `config/settings.py`
2. Replace the SECRET_KEY with your own secret key
3. You can generate one at: [Django Secret Key Generator](https://djecrety.ir/)

### Step 5: Set up Database
```bash
python manage.py migrate
```

### Step 6: Create Admin User (Optional)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

## 🏃‍♂️ How to Run the Application

### Method 1: Using Django's Built-in Server
1. Make sure your virtual environment is activated
2. In the project directory, run:
   ```bash
   python manage.py runserver
   ```
3. Open your web browser and go to: http://127.0.0.1:8000/

### Method 2: Using the Custom Start Script
1. Double-click `start.py` file
2. Or run in terminal:
   ```bash
   python start.py
   ```

### Method 3: Using the Windows Batch File
- Double-click `uruchom.bat` (for Windows users)

## 🖥️ Creating a Desktop Shortcut

### Windows Instructions:

#### Option 1: Batch File Shortcut (Recommended)
1. Right-click on `uruchom.bat` in your project folder
2. Select "Create shortcut"
3. Move the shortcut to your Desktop
4. Right-click the shortcut and select "Properties"
5. Click "Change Icon" and browse to `icon/logo.ico` in your project folder
6. Click OK to apply

#### Option 2: Python Script Shortcut
1. Right-click on your Desktop
2. Select "New" → "Shortcut"
3. In the location field, enter:
   ```
   "C:\Path\To\Your\Python\python.exe" "C:\Path\To\Your\Project\start.py"
   ```
   (Replace with your actual paths)
4. Click "Next"
5. Name it "ToDoList" and click "Finish"
6. Right-click the shortcut → "Properties" → "Change Icon"
7. Browse and select `icon/logo.ico` from your project folder

#### Option 3: Browser Shortcut
1. Start the Django server (using any method above)
2. Open your browser and go to http://127.0.0.1:8000/
3. In your browser, click on the menu (3 dots) → "More Tools" → "Create Shortcut"
4. Check "Open as window" for a more app-like experience
5. Click "Create"

### Mac Instructions:
1. Open "Script Editor"
2. Enter this AppleScript:
   ```applescript
   tell application "Terminal"
       do script "cd /path/to/your/project && source venv/bin/activate && python manage.py runserver"
   end tell
   ```
3. Save as "Application" to your Desktop

### Linux Instructions:
1. Create a `.desktop` file:
   ```bash
   nano ~/Desktop/todolist.desktop
   ```
2. Add this content:
   ```ini
   [Desktop Entry]
   Version=1.0
   Type=Application
   Name=ToDoList
   Icon=/path/to/your/project/icon/logo.ico
   Exec=/path/to/your/project/venv/bin/python /path/to/your/project/start.py
   Comment=Django ToDoList Application
   Categories=Development;
   Terminal=false
   ```
3. Make it executable:
   ```bash
   chmod +x ~/Desktop/todolist.desktop
   ```

## 📱 Usage

1. **Adding a Task:** Click the "Add Task" button and enter your task details
2. **Editing a Task:** Click on any existing task to modify it
3. **Deleting a Task:** Use the delete button next to completed tasks
4. **Admin Panel:** Access http://127.0.0.1:8000/admin/ for advanced management

## 🛡️ Security Notes

- The included SECRET_KEY is for development only
- **NEVER** use the default SECRET_KEY in production
- Change the SECRET_KEY before deploying to a public server
- Keep your database file (`db.sqlite3`) private

## 📁 Project Structure

```
ToDoList/
├── config/                 # Django project configuration
│   ├── settings.py        # Main settings file
│   ├── urls.py           # URL routing
│   └── ...
├── todo/                   # Todo application
│   ├── models.py         # Database models
│   ├── views.py          # View logic
│   ├── urls.py           # App-specific URLs
│   └── ...
├── icon/                   # Application icons
├── manage.py              # Django management script
├── start.py               # Custom startup script
├── uruchom.bat           # Windows batch file
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🆘 Troubleshooting

### Common Issues:

1. **"python is not recognized"**
   - Make sure Python is installed and added to your system PATH
   - Try using `python3` instead of `python`

2. **"Permission denied" on batch file**
   - Right-click the batch file → "Run as administrator"

3. **Port already in use**
   - The default port 8000 might be busy
   - Try: `python manage.py runserver 8001`

4. **Virtual environment issues**
   - Make sure to activate the virtual environment before running commands
   - Recreate the virtual environment if needed

### Getting Help:
- Check the Django documentation: https://docs.djangoproject.com/
- Ensure all dependencies are installed correctly
- Verify that you're in the correct project directory

## 📝 License

This project is for educational and personal use.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

**Enjoy organizing your tasks with ToDoList! 📝✨**