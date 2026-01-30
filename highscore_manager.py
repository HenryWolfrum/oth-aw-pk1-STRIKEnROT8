import json
import os


class HighscoreManager:
    """Verwaltet das Laden, Speichern und Anzeigen von Highscores"""

    HIGHSCORE_FILE = "highscores.json"
    MAX_HIGHSCORES = 10
    MAX_NAME_LENGTH = 15

    def __init__(self):
        self.highscores = []
        self.load_highscores()

    def load_highscores(self):
        """Lädt Highscores aus der JSON-Datei"""
        try:
            if os.path.exists(self.HIGHSCORE_FILE):
                with open(self.HIGHSCORE_FILE, 'r', encoding='utf-8') as f:
                    self.highscores = json.load(f)
                # Sortieren nach Score (absteigend)
                self.highscores.sort(key=lambda x: x['score'], reverse=True)
            else:
                self.highscores = []
        except Exception as e:
            print(f"Fehler beim Laden der Highscores: {e}")
            self.highscores = []

    def save_highscores(self):
        """Speichert Highscores in die JSON-Datei"""
        try:
            with open(self.HIGHSCORE_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.highscores, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Fehler beim Speichern der Highscores: {e}")

    def is_highscore(self, score):
        """
        Prüft ob der Score ein Highscore ist
        Returns: True wenn Score in Top 10 ist oder Liste noch nicht voll
        """
        if len(self.highscores) < self.MAX_HIGHSCORES:
            return True

        # Prüfe ob Score besser als der schlechteste Highscore ist
        return score > self.highscores[-1]['score']

    def add_or_update_highscore(self, name, score, round_reached):
        """
        Fügt einen neuen Highscore hinzu oder updated existierenden Namen

        Args:
            name: Spielername (max MAX_NAME_LENGTH Zeichen)
            score: Erreichte Punktzahl
            round_reached: Erreichte Runde

        Returns:
            tuple: (was_added: bool, rank: int) - Wurde hinzugefügt und welcher Rang
        """
        # Name kürzen falls zu lang
        name = name[:self.MAX_NAME_LENGTH].strip()

        if not name:
            name = "Anonymous"

        # Prüfe ob Name bereits existiert
        existing_entry = None
        for entry in self.highscores:
            if entry['name'].lower() == name.lower():
                existing_entry = entry
                break

        if existing_entry:
            # Update nur wenn neuer Score besser ist
            if score > existing_entry['score']:
                existing_entry['score'] = score
                existing_entry['round'] = round_reached
            elif score == existing_entry['score'] and round_reached > existing_entry['round']:
                existing_entry['round'] = round_reached
            else:
                # Kein Update nötig - alter Score war besser
                pass
        else:
            # Neuen Eintrag hinzufügen
            self.highscores.append({
                'name': name,
                'score': score,
                'round': round_reached
            })

        # Sortieren und auf MAX_HIGHSCORES begrenzen
        self.highscores.sort(key=lambda x: x['score'], reverse=True)
        self.highscores = self.highscores[:self.MAX_HIGHSCORES]

        # Speichern
        self.save_highscores()

        # Finde Rang des Eintrags
        rank = None
        for i, entry in enumerate(self.highscores):
            if entry['name'].lower() == name.lower():
                rank = i + 1
                break

        return (True, rank)

    def get_highscores(self):
        """
        Gibt die Highscore-Liste zurück

        Returns:
            list: Liste von dicts mit 'name', 'score', 'round'
        """
        return self.highscores.copy()

    def get_formatted_highscores(self):
        """
        Gibt formatierte Highscore-Strings für die Anzeige zurück

        Returns:
            list: Liste von formatierten Strings
        """
        if not self.highscores:
            return ["Noch keine Highscores vorhanden!"]

        formatted = []
        for i, entry in enumerate(self.highscores):
            rank = i + 1
            name = entry['name']
            score = entry['score']
            round_num = entry['round']

            # Format: "#1  PlayerName........Score: 1234  Round: 5"
            formatted.append(
                f"#{rank:2d}  {name:{self.MAX_NAME_LENGTH}}  "
                f"Score: {score:6d}  Round: {round_num:3d}"
            )

        return formatted

    "REFERENZ: https://claude.ai/public/artifacts/c551899d-8d7a-4c37-b225-6ef7ef98f654"
    "Highscore Speichern/Laden KI generiert"