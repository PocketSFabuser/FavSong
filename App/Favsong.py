import sys
from PyQt6.QtWidgets import QApplication
from config import Config
from presence import FavSongPresence
from ui import FavSongUI


def main():
    """Запуск FavSong."""
    config = Config()
    presence = FavSongPresence()
    
    app = QApplication(sys.argv)
    app.setApplicationName("FavSong")
    
    window = FavSongUI(config, presence)
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()