from domain.model.game import CurrentGame
from datasource.model.game_data import GameData
from datasource.model.board_data import BoardData

class DomainDataMapper:
    @staticmethod
    def to_data(domain_game: CurrentGame) -> GameData:
        board_matrix = domain_game.board.matrix
        return GameData(domain_game.id, board_matrix)

    @staticmethod
    def to_domain(data_game: GameData) -> CurrentGame:
        from domain.model.board import Board
        from domain.model.game import CurrentGame
        board = Board(data_game.board.matrix)
        return CurrentGame(data_game.id, board)
