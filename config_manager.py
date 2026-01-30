import json
import os


class ConfigManager:
    """Verwaltet die Spiel-Konfiguration"""

    CONFIG_FILE = "config.json"

    # Default-Werte falls config.json nicht existiert
    DEFAULT_CONFIG = {
        "start_round": 1,
        "round_time_bonus": 15
    }

    def __init__(self):
        self.config = self.load_config()

    def load_config(self):
        """Lädt die Config aus der JSON-Datei oder erstellt eine neue"""
        try:
            if os.path.exists(self.CONFIG_FILE):
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # Erstelle neue config.json mit Default-Werten
                self.save_config(self.DEFAULT_CONFIG)
                return self.DEFAULT_CONFIG.copy()
        except Exception as e:
            print(f"Fehler beim Laden der Config: {e}")
            print("Verwende Standard-Einstellungen.")
            return self.DEFAULT_CONFIG.copy()

    def save_config(self, config=None):
        """Speichert die Config in die JSON-Datei"""
        try:
            if config is None:
                config = self.config

            with open(self.CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Fehler beim Speichern der Config: {e}")

    @property
    def start_round(self):
        return self.config.get("start_round", 1)

    @property
    def round_time_bonus(self):
        return self.config.get("round_time_bonus", 15)

"REFERENZ: https://claude.ai/public/artifacts/ce04ff52-1f43-4887-9719-be7d9fa81f10"
"Config Logik und Funktion KI generiert"