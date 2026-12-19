import time
from pypresence import Presence
from pypresence.exceptions import DiscordNotFound, DiscordError


class FavSongPresence:
    
    CLIENT_ID = "1583803035019378700"  
    
    def __init__(self):
        self.rpc = None
        self.connected = False
        self.start_time = int(time.time())
    
    def connect(self):
        """Подключается к Discord."""
        try:
            self.rpc = Presence(self.CLIENT_ID)
            self.rpc.connect()
            self.connected = True
            return True
        except (DiscordNotFound, DiscordError):
            self.connected = False
            return False
    
    def disconnect(self):
        """Отключается от Discord."""
        if self.rpc and self.connected:
            try:
                self.rpc.close()
            except:
                pass
            self.connected = False
    
    def update(self, title, artist, cover_url=""):
        """Обновляет статус в Discord."""
        if not self.connected or not self.rpc:
            return False
        
        try:
            payload = {
                "details": f"🎵 {title}" if title else "Нет песни",
                "state": f"🎤 {artist}" if artist else "Неизвестный исполнитель",
                "start": self.start_time
            }
            
            # Добавляем обложку, если указан URL
            if cover_url:
                payload["large_image"] = cover_url
                payload["large_text"] = f"{title} - {artist}"
            
            self.rpc.update(**payload)
            return True
            
        except Exception as e:
            print(f"Ошибка обновления: {e}")
            return False
    
    def clear(self):
        """Очищает статус."""
        if self.connected and self.rpc:
            try:
                self.rpc.clear()
            except:
                pass