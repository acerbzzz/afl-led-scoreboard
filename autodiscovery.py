"""Background fixture discovery, independent of the matrix worker."""
import json
import threading
import time
from urllib.request import Request, urlopen
from sports import URLS, fixtures

class Discovery:
    def __init__(self, interval=120, fetch=None):
        self.interval = interval
        self.fetch = fetch or self._fetch
        self.lock = threading.Lock()
        self.catalogs = {}
        self.thread = None

    @staticmethod
    def _fetch(url):
        with urlopen(Request(url, headers={"User-Agent":"Pi sports scoreboard"}), timeout=8) as response:
            return json.load(response)

    def refresh(self):
        for sport, url in URLS.items():
            try:
                games = []
                fixtures(sport, self.fetch(url), games)
                with self.lock:
                    self.catalogs[sport] = (time.monotonic(), games)
            except (OSError, ValueError, KeyError, TypeError, AttributeError):
                continue

    def snapshot(self):
        with self.lock:
            return {sport: games for sport, (stamp, games) in self.catalogs.items()
                    if time.monotonic() - stamp < self.interval * 3}

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        def loop():
            self.refresh()
        self.thread = threading.Thread(target=loop, daemon=True)
        self.thread.start()
