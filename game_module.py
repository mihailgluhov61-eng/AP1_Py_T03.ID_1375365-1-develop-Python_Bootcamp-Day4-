from domain.service.game_service_interface import GameServiceInterface
from web.mapper.domain_web_mapper import DomainWebMapper
from web.model.game_dto import GameDTO

class GameModule:
    """Модуль веб-сервиса, обрабатывает логику контроллера с помощью сервиса домена."""
    def __init__(self, service: GameServiceInterface):
        self.service = service

    def play_move(self, game_dto: GameDTO) -> GameDTO:
        # Преобразуем DTO в доменную модель
        domain_game = DomainWebMapper.from_dto(game_dto)
        # Получаем новый ход от сервиса (доменной логики)
        updated_game = self.service.get_next_move(domain_game)
        # Преобразуем доменную модель обратно в DTO
        return DomainWebMapper.to_dto(updated_game)
