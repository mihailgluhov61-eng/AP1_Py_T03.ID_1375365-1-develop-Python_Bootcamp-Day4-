from domain.model.game import CurrentGame
from web.model.game_dto import GameDTO
from web.model.board_dto import BoardDTO

class DomainWebMapper:
    """Преобразование между доменной моделью CurrentGame и веб-DTO."""
    @staticmethod
    def to_dto(domain_game: CurrentGame) -> GameDTO:
        board_dto = BoardDTO(domain_game.board.matrix)
        return GameDTO(
            domain_game.id,
            board_dto,
            status=getattr(domain_game, "status", "in_progress"),
            winner=getattr(domain_game, "winner", None),
            new_game=getattr(domain_game, "new_game", False),
            final_board=getattr(domain_game, "final_board", None),
            message=getattr(domain_game, "message", None),
        )

    @staticmethod
    def from_dto(dto: GameDTO) -> CurrentGame:
        from uuid import UUID
        from domain.model.board import Board
        game_id = UUID(str(dto.id))
        board_matrix = dto.board.matrix
        return CurrentGame(game_id, Board(board_matrix))
