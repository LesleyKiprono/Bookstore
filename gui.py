import sys
import requests
import json
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTableWidget, QTableWidgetItem, QLabel,
    QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox, QListWidget,
    QListWidgetItem, QMessageBox, QTabWidget, QFormLayout, QProgressBar
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QFont
import time

# API Configuration
API_BASE_URL = "http://localhost:5000/api"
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
            QMainWindow {
                background-color: #f0f0f0;
            }
            QTabWidget::pane {
                border: 1px solid #ddd;
            }
            QTabBar::tab {
                background-color: #e0e0e0;
                color: #333;
                padding: 5px 20px;
                border: 1px solid #999;
            }
            QTabBar::tab:selected {
                background-color: #667eea;
                color: white;
            }
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #764ba2;
            }
            QPushButton:pressed {
                background-color: #5a6fd8;
            }
            QPushButton#deleteBtn {
                background-color: #ff6b6b;
            }
            QPushButton#deleteBtn:hover {
                background-color: #ff5252;
            }
            QTableWidget {
                background-color: white;
                gridline-color: #ddd;
                border: 1px solid #ddd;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #667eea;
                color: white;
                padding: 5px;
                border: none;
            }
            QLineEdit, QTextEdit, QSpinBox, QDoubleSpinBox {
                border: 2px solid #ddd;
                padding: 5px;
                border-radius: 4px;
            }
            QLineEdit:focus, QTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
                border: 2px solid #667eea;
            }
            QLabel {
                color: #333;
            }
            QListWidget {
                border: 1px solid #ddd;
                border-radius: 4px;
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
        controls_layout.addWidget(refresh_btn)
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
        
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Film description")
        self.description_input.setMaximumHeight(100)
        form_layout.addRow("Description:", self.description_input)
        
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
        
        # Cast
        cast_layout = QHBoxLayout()
        self.cast_input = QLineEdit()
        self.cast_input.setPlaceholderText("e.g., Actor Name")
        add_cast_btn = QPushButton("Add Actor")
        add_cast_btn.clicked.connect(self.add_cast)
        cast_layout.addWidget(self.cast_input)
        cast_layout.addWidget(add_cast_btn)
        form_layout.addRow("Add Cast:", cast_layout)
        
        self.cast_list = QListWidget()
        self.cast_list.setMaximumHeight(80)
        form_layout.addRow("Cast:", self.cast_list)
        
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
    
    def add_cast(self):
        actor = self.cast_input.text().strip()
        if actor:
            self.cast_list.addItem(actor)
            self.cast_input.clear()
    
    def load_films(self):
        try:
            response = requests.get(f"{API_BASE_URL}/films")
            self.films = response.json()
            self.display_films()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load films: {str(e)}")
        def load_films(self):
            """Load films with retry logic"""
            for attempt in range(MAX_RETRIES):
                try:
                    response = requests.get(f"{API_BASE_URL}/films", timeout=5)
                    response.raise_for_status()
                    self.films = response.json()
                    self.display_films()
                    return
                except requests.exceptions.ConnectionError:
                    if attempt < MAX_RETRIES - 1:
                        time.sleep(RETRY_DELAY)
                    else:
                        QMessageBox.critical(
                            self, 
                            "Connection Error",
                            f"Cannot connect to backend at {API_BASE_URL}\n\n"
                            "Make sure to run: python app/app.py"
                        )
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"Failed to load films: {str(e)}")
                    return
    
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
        <b>Genres:</b> {', '.join(self.selected_film['genre'])}<br>
        <b>Cast:</b> {', '.join(self.selected_film['cast'])}<br><br>
        <b>Description:</b><br>{self.selected_film['description']}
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
        
        # Collect cast
        cast = []
        for i in range(self.cast_list.count()):
            cast.append(self.cast_list.item(i).text())
        
        film_data = {
            "title": title,
            "director": director,
            "year": self.year_input.value(),
            "duration": self.duration_input.value(),
            "rating": self.rating_input.value(),
            "description": self.description_input.toPlainText(),
            "genre": genres,
            "cast": cast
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
        self.description_input.clear()
        self.genres_list.clear()
        self.cast_list.clear()
        self.genre_input.clear()
        self.cast_input.clear()
    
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
                response = requests.delete(f"{API_BASE_URL}/films/{self.selected_film['id']}")
                if response.status_code == 200:
                    QMessageBox.information(self, "Success", "Film deleted successfully!")
                    self.load_films()
                    self.selected_film = None
                    self.details_text.clear()
                else:
                    QMessageBox.critical(self, "Error", "Failed to delete film!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete film: {str(e)}")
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
    window = FilmLibraryApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
