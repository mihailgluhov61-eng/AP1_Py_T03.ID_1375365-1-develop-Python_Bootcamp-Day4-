from typing import Any, Optional

class GameDTO:
    """DTO для текущей игры (UUID, поле и статус результата)."""
    def __init__(
        self,
        game_id: Any,
        board,
        status: str = "in_progress",         
        winner: Optional[str] = None,        
        new_game: bool = False,              
        final_board: Optional[list] = None,  
        message: Optional[str] = None
    ):
        self.id = str(game_id)
        self.board = board  
        self.status = status
        self.winner = winner
        self.new_game = new_game
        self.final_board = final_board
        self.message = message

    def to_dict(self):
        data = {
            'id': self.id,
            'board': self.board.to_dict(),
            'status': self.status,
            'winner': self.winner,
            'new_game': self.new_game,
            'message': self.message,
        }
        if self.final_board is not None:
            data['final_board'] = {'matrix': self.final_board}
        return data

    @classmethod
    def from_dict(cls, data: dict):
        board_data = data.get('board')
        if board_data:
            from web.model.board_dto import BoardDTO
            board_dto = BoardDTO.from_dict(board_data)
        else:
            board_dto = None
        return cls(game_id=data.get('id'), board=board_dto)
