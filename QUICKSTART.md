# 🎬 Film Library - Quick Start Guide

## ⚡ Fastest Way to Run

### Option 1: PowerShell (Recommended for Windows)
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process -Force
.\run.ps1
```

### Option 2: Command Prompt (Batch File)
```cmd
cd c:\Users\Lesley\OneDrive\Documents\Bookstore
run.bat
```

### Option 3: Manual Setup (Full Control)

**Step 1: Install Dependencies**
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
pip install -r requirements.txt
```

**Step 2: Start Backend (Terminal 1)**
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
python app/app.py
```
Wait for the message: `Running on http://127.0.0.1:5000`

**Step 3: Start GUI (Terminal 2)**
```powershell
cd "c:\Users\Lesley\OneDrive\Documents\Bookstore"
python gui.py
```

## ✅ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'PyQt5'"
**Solution:** Install dependencies again
```powershell
pip install PyQt5 flask flask-cors requests
```

### Issue: "Connection refused" error in GUI
**Solution:** Make sure Flask backend is running in another terminal
```powershell
python app/app.py
```

### Issue: "Port 5000 already in use"
**Solution 1:** Kill the process using port 5000
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Solution 2:** Change port in `app/app.py` (last line):
```python
app.run(debug=True, port=5001)
```
Then update `API_BASE_URL` in `gui.py` to use port 5001

### Issue: GUI window doesn't open
**Solution:** Check Python installation
```powershell
python --version
python -c "import PyQt5; print(PyQt5.__version__)"
```

### Issue: Films don't load in the GUI
**Solution:** 
1. Check backend is running (look for Flask output in terminal)
2. Wait a few seconds and click "Refresh" button in the GUI
3. Check network connectivity

## 🎯 Features

Once running, you can:
- **Browse Films**: See all 8 pre-loaded films in a table
- **View Details**: Click any film to see full information
- **Add Films**: Use the "Add New Film" tab to add new movies
  - Title and Director are required
  - Add multiple genres and cast members
  - Set year, duration, rating, and description
- **Delete Films**: Select a film and click "Delete Selected Film"
- **Refresh**: Click "Refresh" to reload films from backend

## 📋 System Requirements

- Python 3.7 or higher
- Windows 7 or later
- ~200MB free disk space
- Internet connection not required (runs locally)

## 🔧 Architecture

```
Flask Backend (http://localhost:5000)
    ↓ API Calls
PyQt5 GUI (Desktop Application)
    ↓ User Interface
    [Browse Films] [Add New Film] Tabs
    [Table View] [Details Panel] [Action Buttons]
```

## 📞 Support

If you encounter issues:
1. Check that Python is installed and in your PATH
2. Verify all dependencies are installed
3. Make sure Flask backend is running before GUI
4. Look at the error messages in the terminals
5. Check the file structure:
   - `gui.py` - GUI application
   - `app/app.py` - Flask backend
   - `requirements.txt` - Python dependencies
   - `run.ps1` or `run.bat` - Startup scripts

Enjoy managing your film library! 🎬✨
