from threading import Lock


class GameStore:

    _instance = None
    _instance_lock = Lock()
    _games_lock = Lock()

    def __new__(cls):
        with cls._instance_lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._games = {}
        return cls._instance

    def get_game(self, game_id):
        with self._games_lock:
            return self._games.get(game_id)

    def save_game(self, game_data):
        with self._games_lock:
            self._games[game_data.id] = game_data
