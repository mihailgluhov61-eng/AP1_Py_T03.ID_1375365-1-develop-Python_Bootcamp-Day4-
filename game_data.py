from uuid import UUID
from datasource.model.board_data import BoardData

class GameData:
    def __init__(self, game_id: UUID, board: list):
        self.id = game_id
        if isinstance(board, BoardData):
            self.board = board
        else:
            self.board = BoardData(board)

    def __repr__(self):
        return f"GameData(id={self.id}, board={self.board})"
