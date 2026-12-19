import json
from pathlib import Path


class Config:
    """Управление настройками FavSong."""
    
    def __init__(self):
        self.config_file = Path("FavSong_config.json")
        self.data = self._load()
    
    def _load(self):
        """Загружает настройки из файла."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return self._default()
    
    def _default(self):
        """Настройки по умолчанию."""
        return {
            "title": "",
            "artist": "",
            "cover_url": "",
            "enabled": False
        }
    
    def save(self):
        """Сохраняет настройки в файл."""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
    
    def get(self, key, default=None):
        """Получает значение."""
        return self.data.get(key, default)
    
    def set(self, **kwargs):
        """Устанавливает значения."""
        self.data.update(kwargs)