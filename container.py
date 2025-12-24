from datasource.repository.game_store import GameStore
from datasource.repository.game_repository import GameRepository
from domain.service.game_service_impl import GameServiceImpl

class Container:
    def __init__(self):
        self.store = GameStore()
        self.repository = GameRepository(self.store)
        self.service = GameServiceImpl(self.repository)

container = Container()
