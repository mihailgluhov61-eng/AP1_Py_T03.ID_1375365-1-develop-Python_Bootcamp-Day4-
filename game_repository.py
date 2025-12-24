from uuid import UUID
from datasource.model.game_data import GameData
from datasource.repository.game_store import GameStore

class GameRepository:
    def __init__(self, store: GameStore):
        self.store = store

    def get_game(self, game_id: UUID) -> GameData:
        return self.store.get_game(game_id)

    def save_game(self, game_data: GameData):
        self.store.save_game(game_data)
