import sys
import requests
import json
import time
import os
import subprocess
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTableWidget, QTableWidgetItem, QLabel,
    QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox, QListWidget,
    QListWidgetItem, QMessageBox, QTabWidget, QFormLayout, QProgressBar
)
from PySide6.QtCore import Qt, QThread, Signal, QTimer
from PySide6.QtGui import QFont

# API Configuration
API_BASE_URL = "http://127.0.0.1:5000/api"
MAX_RETRIES = 3
RETRY_DELAY = 1

class FilmLibraryApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🎬 Film Library Manager")
        self.setGeometry(100, 100, 1200, 700)
        self.setStyleSheet(self.get_stylesheet())
        
        self.films = []
        self.selected_film = None
        
        self.init_ui()
        self.load_films()
        
    def get_stylesheet(self):
        return """
            /* Warm brown theme */
            QMainWindow {
                background-color: #FBF5F0; /* warm cream */
                color: #5a341a; /* warm brown text */
            }
            QWidget, QTableWidget, QTableWidget::item, QLabel, QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox, QListWidget, QTabBar, QTabWidget {
                color: #5a341a;
                background-color: transparent;
                font-size: 12px;
            }
            /* Title label specific style */
            QLabel#appTitle {
                background-color: #D9BFA6; /* soft warm tan */
                color: #3a2316;
                padding: 10px 12px;
                border-radius: 8px;
                margin-bottom: 6px;
                font-weight: bold;
            }
            QTabWidget::pane {
                border: 1px solid #e6d7c8;
                background: #fffaf6;
            }
            QTabBar::tab {
                background-color: #E8D6C4; /* light tan */
                color: #4a2f1f; /* brown */
                padding: 6px 20px;
                border: 1px solid #d1bfa8;
                border-radius: 6px;
            }
            QTabBar::tab:selected {
                background-color: #A67C52; /* warm brown */
                color: #fffbe8;
            }
            QPushButton {
                background-color: #8B5E3C; /* brown */
                color: white;
                border: none;
                padding: 8px 14px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #A66B44; /* lighter brown */
            }
            QPushButton:pressed {
                background-color: #7A4F31; /* darker brown */
            }
            QPushButton#deleteBtn {
                background-color: #c94b3c; /* warm red for delete */
            }
            QPushButton#deleteBtn:hover {
                background-color: #b83a2a;
            }
            QTableWidget {
                background-color: #fffdf8;
                gridline-color: #efe1d3;
                border: 1px solid #eadacb;
            }
            QTableWidget::item {
                padding: 4px 6px;
                font-size: 12px;
                font-weight: 500;
            }
            QHeaderView::section {
                background-color: #8B5E3C; /* brown header */
                color: white;
                padding: 6px;
                border: none;
            }
            QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox {
                border: 2px solid #e5d5c6;
                padding: 6px;
                border-radius: 6px;
                background: #fffdf8;
            }
            QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
                border: 2px solid #A67C52; /* warm focus */
            }
            QLabel {
                color: #2b1f15;
            }
            QListWidget {
                border: 1px solid #e6d7c8;
                border-radius: 6px;
                background: #fffdf8;
            }
        """
    
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Title
        title = QLabel("🎬 Film Library Manager")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setObjectName("appTitle")
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        # Tab Widget
        tabs = QTabWidget()
        
        # Films Tab
        films_tab = self.create_films_tab()
        tabs.addTab(films_tab, "Browse Films")
        
        # Add Film Tab
        add_film_tab = self.create_add_film_tab()
        tabs.addTab(add_film_tab, "Add New Film")
        
        main_layout.addWidget(tabs)
        central_widget.setLayout(main_layout)
    
    def create_films_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Controls
        controls_layout = QHBoxLayout()
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_films)
        start_backend_btn = QPushButton("▶️ Start Backend")
        start_backend_btn.clicked.connect(self.start_backend)
        controls_layout.addWidget(refresh_btn)
        controls_layout.addWidget(start_backend_btn)
        controls_layout.addStretch()
        
        layout.addLayout(controls_layout)
        
        # Films Table
        self.films_table = QTableWidget()
        self.films_table.setColumnCount(6)
        self.films_table.setHorizontalHeaderLabels([
            "ID", "Title", "Director", "Year", "Rating", "Genres"
        ])
        self.films_table.setColumnWidth(1, 250)
        self.films_table.setColumnWidth(5, 200)
        self.films_table.itemSelectionChanged.connect(self.on_film_selected)
        
        layout.addWidget(self.films_table)
        
        # Film Details
        details_layout = QVBoxLayout()
        details_layout.addWidget(QLabel("Film Details:"))
        
        self.details_text = QTextEdit()
        self.details_text.setReadOnly(True)
        self.details_text.setMaximumHeight(200)
        details_layout.addWidget(self.details_text)
        
        # Action Buttons
        action_layout = QHBoxLayout()
        delete_btn = QPushButton("🗑️ Delete Selected Film")
        delete_btn.setObjectName("deleteBtn")
        delete_btn.clicked.connect(self.delete_film)
        action_layout.addStretch()
        action_layout.addWidget(delete_btn)
        
        details_layout.addLayout(action_layout)
        layout.addLayout(details_layout)
        
        widget.setLayout(layout)
        return widget
    
    def create_add_film_tab(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Form
        form_layout = QFormLayout()
        
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Required")
        form_layout.addRow("Title:", self.title_input)
        
        self.director_input = QLineEdit()
        self.director_input.setPlaceholderText("Required")
        form_layout.addRow("Director:", self.director_input)
        
        self.year_input = QSpinBox()
        self.year_input.setMinimum(1900)
        self.year_input.setMaximum(2050)
        self.year_input.setValue(2024)
        form_layout.addRow("Year:", self.year_input)
        
        self.duration_input = QSpinBox()
        self.duration_input.setMinimum(0)
        self.duration_input.setMaximum(600)
        form_layout.addRow("Duration (minutes):", self.duration_input)
        
        self.rating_input = QDoubleSpinBox()
        self.rating_input.setMinimum(0.0)
        self.rating_input.setMaximum(10.0)
        self.rating_input.setSingleStep(0.1)
        form_layout.addRow("Rating (0-10):", self.rating_input)

        # Summary (brief)
        self.summary_input = QTextEdit()
        self.summary_input.setMaximumHeight(80)
        self.summary_input.setPlaceholderText("Brief summary / synopsis (optional)")
        form_layout.addRow("Summary:", self.summary_input)
        
        # Genres
        genres_layout = QHBoxLayout()
        self.genre_input = QLineEdit()
        self.genre_input.setPlaceholderText("e.g., Drama, Action")
        add_genre_btn = QPushButton("Add Genre")
        add_genre_btn.clicked.connect(self.add_genre)
        genres_layout.addWidget(self.genre_input)
        genres_layout.addWidget(add_genre_btn)
        form_layout.addRow("Add Genres:", genres_layout)
        
        self.genres_list = QListWidget()
        self.genres_list.setMaximumHeight(80)
        form_layout.addRow("Genres:", self.genres_list)
        
        
        # Cast removed for film-only GUI
        
        layout.addLayout(form_layout)
        layout.addStretch()
        
        # Submit Button
        submit_btn = QPushButton("➕ Add Film to Library")
        submit_btn.setMinimumHeight(40)
        submit_font = QFont()
        submit_font.setPointSize(12)
        submit_font.setBold(True)
        submit_btn.setFont(submit_font)
        submit_btn.clicked.connect(self.add_film)
        layout.addWidget(submit_btn)
        
        widget.setLayout(layout)
        return widget
    
    def add_genre(self):
        genre = self.genre_input.text().strip()
        if genre:
            self.genres_list.addItem(genre)
            self.genre_input.clear()
    
    
    def load_films(self):
        """Load films with retry logic"""
        for attempt in range(MAX_RETRIES):
            try:
                response = requests.get(f"{API_BASE_URL}/films", timeout=5)
                response.raise_for_status()
                self.films = response.json()
                self.display_films()
                return
            except requests.exceptions.RequestException:
                if attempt < MAX_RETRIES - 1:
                    time.sleep(RETRY_DELAY)
                    continue
                # Offer clearer instructions and a way to start backend
                QMessageBox.critical(
                    self,
                    "Connection Error",
                    f"Cannot connect to backend at {API_BASE_URL}\n\nStart the backend first (recommended):\npython app/app.py\n\nOr click 'Start Backend' to launch it from this GUI."
                )
                return

    def start_backend(self):
        """Attempt to start the Flask backend as a detached process using the same Python interpreter.
        This will create a background process and then retry loading films after a short delay.
        """
        try:
            if getattr(self, '_backend_started', False):
                QMessageBox.information(self, 'Backend', 'Backend already started (or attempted).')
                return

            python_exe = sys.executable or 'python'
            backend_path = os.path.join(os.getcwd(), 'app', 'app.py')
            # Creation flags to detach process on Windows
            creationflags = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
            logfile = open(os.path.join(os.getcwd(), 'backend_gui.log'), 'a', encoding='utf-8')
            subprocess.Popen([python_exe, backend_path], stdout=logfile, stderr=logfile, cwd=os.getcwd(), creationflags=creationflags)
            self._backend_started = True
            # Give the backend a moment to start, then retry loading films
            QTimer.singleShot(1500, self.load_films)
            QMessageBox.information(self, 'Backend', 'Attempted to start backend; retrying connection...')
        except Exception as e:
            QMessageBox.critical(self, 'Backend Error', f'Failed to start backend: {e}')
    
    def display_films(self):
        self.films_table.setRowCount(0)
        
        for film in self.films:
            row = self.films_table.rowCount()
            self.films_table.insertRow(row)
            
            self.films_table.setItem(row, 0, QTableWidgetItem(str(film["id"])))
            self.films_table.setItem(row, 1, QTableWidgetItem(film["title"]))
            self.films_table.setItem(row, 2, QTableWidgetItem(film["director"]))
            self.films_table.setItem(row, 3, QTableWidgetItem(str(film["year"])))
            self.films_table.setItem(row, 4, QTableWidgetItem(str(film["rating"])))
            
            genres = ", ".join(film["genre"])
            self.films_table.setItem(row, 5, QTableWidgetItem(genres))
    
    def on_film_selected(self):
        current_row = self.films_table.currentRow()
        if current_row >= 0:
            film_id = int(self.films_table.item(current_row, 0).text())
            self.selected_film = next((f for f in self.films if f["id"] == film_id), None)
            self.display_film_details()
    
    def display_film_details(self):
        if not self.selected_film:
            return
        details = f"""
        <b>Title:</b> {self.selected_film['title']}<br>
        <b>Director:</b> {self.selected_film['director']}<br>
        <b>Year:</b> {self.selected_film['year']}<br>
        <b>Duration:</b> {self.selected_film['duration']} minutes<br>
        <b>Rating:</b> {self.selected_film['rating']}/10<br>
        <b>Genres:</b> {', '.join(self.selected_film.get('genre', []))}<br>
        <b>Summary:</b> {self.selected_film.get('summary', '')}
        """
        
        self.details_text.setHtml(details)
    
    def add_film(self):
        title = self.title_input.text().strip()
        director = self.director_input.text().strip()
        
        if not title or not director:
            QMessageBox.warning(self, "Validation Error", "Title and Director are required!")
            return
        
        # Collect genres
        genres = []
        for i in range(self.genres_list.count()):
            genres.append(self.genres_list.item(i).text())
        film_data = {
            "title": title,
            "director": director,
            "year": self.year_input.value(),
            "duration": self.duration_input.value(),
            "rating": self.rating_input.value(),
            "genre": genres,
            "summary": self.summary_input.toPlainText().strip(),
        }
        
        
        try:
            response = requests.post(f"{API_BASE_URL}/films", json=film_data)
            if response.status_code == 201:
                QMessageBox.information(self, "Success", "Film added successfully!")
                self.clear_form()
                self.load_films()
            else:
                QMessageBox.critical(self, "Error", f"Failed to add film: {response.text}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to add film: {str(e)}")
            try:
                response = requests.post(f"{API_BASE_URL}/films", json=film_data, timeout=5)
                if response.status_code == 201:
                    QMessageBox.information(self, "Success", "Film added successfully!")
                    self.clear_form()
                    self.load_films()
                else:
                    QMessageBox.critical(self, "Error", f"Failed to add film: {response.text}")
            except requests.exceptions.ConnectionError:
                QMessageBox.critical(
                    self, 
                    "Connection Error",
                    f"Cannot connect to backend. Make sure Flask is running:\npython app/app.py"
                )
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to add film: {str(e)}")
    
    def clear_form(self):
        self.title_input.clear()
        self.director_input.clear()
        self.year_input.setValue(2024)
        self.duration_input.setValue(0)
        self.rating_input.setValue(0)
        self.genres_list.clear()
        self.genre_input.clear()
        self.summary_input.clear()
        
    
    def delete_film(self):
        if not self.selected_film:
            QMessageBox.warning(self, "Warning", "Please select a film to delete!")
            return
        
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete '{self.selected_film['title']}'?",
            QMessageBox.Yes | QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                response = requests.delete(
                    f"{API_BASE_URL}/films/{self.selected_film['id']}",
                    timeout=5
                )
                if response.status_code == 200:
                    QMessageBox.information(self, "Success", "Film deleted successfully!")
                    self.load_films()
                    self.selected_film = None
                    self.details_text.clear()
                else:
                    QMessageBox.critical(self, "Error", "Failed to delete film!")
            except requests.exceptions.ConnectionError:
                QMessageBox.critical(
                    self,
                    "Connection Error",
                    f"Cannot connect to backend. Make sure Flask is running:\npython app/app.py"
                )
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete film: {str(e)}")


def main():
    app = QApplication(sys.argv)
    # Set the application-wide font to Times New Roman for a consistent look
    default_font = QFont("Times New Roman")
    default_font.setPointSize(10)
    app.setFont(default_font)
    window = FilmLibraryApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
