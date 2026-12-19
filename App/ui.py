from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QCheckBox, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class FavSongUI(QMainWindow):
    """Главное окно FavSong."""
    
    def __init__(self, config, presence):
        super().__init__()
        self.config = config
        self.presence = presence
        
        self.setWindowTitle("FavSong")
        self.setMinimumSize(450, 350)
        
        self._init_ui()
        self._load_config()
    
    def _init_ui(self):
        """Создаёт интерфейс."""
        central = QWidget()
        self.setCentralWidget(central)
        
        layout = QVBoxLayout(central)
        layout.setSpacing(15)
        layout.setContentsMargins(25, 25, 25, 25)
        
        # Заголовок
        title = QLabel("FavSong")
        title.setFont(QFont("Arial", 20, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Статус
        self.status = QLabel("Не подключено")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status.setStyleSheet("color: gray; font-size: 12px;")
        layout.addWidget(self.status)
        
        # Поле названия
        layout.addWidget(QLabel("Название песни:"))
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Например: Walk")
        self.title_input.textChanged.connect(self._auto_save)
        self.title_input.setStyleSheet("padding: 8px;")
        layout.addWidget(self.title_input)
        
        # Поле исполнителя
        layout.addWidget(QLabel("Исполнитель:"))
        self.artist_input = QLineEdit()
        self.artist_input.setPlaceholderText("Например: Pantera")
        self.artist_input.textChanged.connect(self._auto_save)
        self.artist_input.setStyleSheet("padding: 8px;")
        layout.addWidget(self.artist_input)
        
        # Поле обложки
        layout.addWidget(QLabel("Обложка (URL, необязательно):"))
        self.cover_input = QLineEdit()
        self.cover_input.setPlaceholderText("https://example.com/cover.jpg")
        self.cover_input.textChanged.connect(self._auto_save)
        self.cover_input.setStyleSheet("padding: 8px;")
        layout.addWidget(self.cover_input)
        
        # Чекбокс включения
        self.enabled_check = QCheckBox("Показывать в Discord")
        self.enabled_check.stateChanged.connect(self._on_toggle)
        self.enabled_check.setStyleSheet("font-size: 13px; padding: 5px;")
        layout.addWidget(self.enabled_check)
        
        # Кнопка обновления
        self.update_btn = QPushButton("Обновить статус")
        self.update_btn.clicked.connect(self._manual_update)
        self.update_btn.setStyleSheet("""
            QPushButton {
                background-color: #5865F2;
                color: white;
                padding: 12px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #4752C4;
            }
        """)
        layout.addWidget(self.update_btn)
        
        # Подсказка
        hint = QLabel(
            "Просто введите название и исполнителя. "
            "Обложка загрузится автоматически по URL."
        )
        hint.setWordWrap(True)
        hint.setStyleSheet("color: gray; font-size: 11px; padding: 10px;")
        layout.addWidget(hint)
        
        layout.addStretch()
    
    def _load_config(self):
        """Загружает настройки."""
        self.title_input.setText(self.config.get("title", ""))
        self.artist_input.setText(self.config.get("artist", ""))
        self.cover_input.setText(self.config.get("cover_url", ""))
        self.enabled_check.setChecked(self.config.get("enabled", False))
        
        if self.config.get("enabled", False):
            self._connect()
    
    def _auto_save(self):
        """Автосохранение при изменении."""
        self.config.set(
            title=self.title_input.text(),
            artist=self.artist_input.text(),
            cover_url=self.cover_input.text()
        )
        self.config.save()
    
    def _on_toggle(self, state):
        """Включение/выключение."""
        enabled = state == Qt.CheckState.Checked.value
        self.config.set(enabled=enabled)
        self.config.save()
        
        if enabled:
            self._connect()
        else:
            self._disconnect()
    
    def _connect(self):
        """Подключается к Discord."""
        if self.presence.connect():
            self.status.setText("Подключено к Discord")
            self.status.setStyleSheet("color: green; font-size: 12px;")
            self._update()
        else:
            self.status.setText("Ошибка подключения")
            self.status.setStyleSheet("color: red; font-size: 12px;")
            QMessageBox.warning(
                self,
                "Ошибка",
                "Не удалось подключиться к Discord.\nУбедитесь, что Discord запущен."
            )
    
    def _disconnect(self):
        """Отключается от Discord."""
        self.presence.clear()
        self.presence.disconnect()
        self.status.setText("Отключено")
        self.status.setStyleSheet("color: gray; font-size: 12px;")
    
    def _manual_update(self):
        """Ручное обновление."""
        self._auto_save()
        self._update()
    
    def _update(self):
        """Обновляет статус."""
        if not self.enabled_check.isChecked():
            return
        
        title = self.title_input.text()
        artist = self.artist_input.text()
        
        if not title and not artist:
            self.presence.clear()
            return
        
        if self.presence.update(
            title,
            artist,
            self.cover_input.text()
        ):
            self.status.setText("Статус обновлён")
            self.status.setStyleSheet("color: green; font-size: 12px;")
        else:
            self.status.setText("Ошибка обновления")
            self.status.setStyleSheet("color: red; font-size: 12px;")
    
    def closeEvent(self, event):
        """При закрытии."""
        self._auto_save()
        self.presence.disconnect()
        event.accept()