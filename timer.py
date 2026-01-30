import time
import threading


# Wird für das Tracken der Zeit in den einzelnen Runden verwendet
class Timer:
    current_time = 0
    mainRend = None
    mainGM = None
    NEW_ROUND_TIME_BONUS = 10
    _thread = None
    _running = False

    def __init__(self, startTime, mainRend,mainGM):
        self.current_time = startTime
        self.mainRend = mainRend
        self.mainGM = mainGM

    def startTimer(self):
        """Startet den Timer in einem separaten Thread"""
        if self._running:
            return

        self._running = True
        self._thread = threading.Thread(target=self._countdown, daemon=True)
        self._thread.start()

    def _countdown(self):
        while self.current_time > 0 and self._running:
            self.current_time -= 1
            self.mainRend.updateDisplay("Timer", self.current_time)

            if self.current_time > 0:  # Nur schlafen wenn nicht bei 0
                time.sleep(1)

        # Nur gameOver aufrufen wenn der Timer noch läuft
        if self._running:
            self.mainGM.gameOver()

    def addTimer(self, add):
        self.current_time += add

    def stop(self):
        """Stoppt den Timer"""
        self._running = False


"REFERENZ:https://claude.ai/share/ef7ad17d-17b3-491c-85f2-964c13ca969f"
"Timer-Logik KI generiert"