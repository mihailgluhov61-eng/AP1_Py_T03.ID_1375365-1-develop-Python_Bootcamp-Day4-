from uuid import UUID
from typing import Optional
from domain.model.board import Board

class CurrentGame:
    def __init__(
        self,
        game_id: UUID,
        board: Board,
        status: str = "in_progress",
        winner: Optional[str] = None,
        new_game: bool = False,
        final_board: Optional[list] = None,
        message: Optional[str] = None,
    ):
        self.id = game_id
        self.board = board

        self.status = status
        self.winner = winner
        self.new_game = new_game
        self.final_board = final_board
        self.message = message

    def __repr__(self):
        return f"CurrentGame(id={self.id}, board={self.board})"
