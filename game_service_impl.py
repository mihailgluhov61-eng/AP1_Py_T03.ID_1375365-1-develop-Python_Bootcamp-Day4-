from typing import Optional
from domain.service.game_service_interface import GameServiceInterface
from domain.model.game import CurrentGame
from datasource.model.game_data import GameData
from datasource.repository.game_repository import GameRepository
from datasource.mapper.domain_data_mapper import DomainDataMapper

class GameServiceImpl(GameServiceInterface):
    """Реализация сервиса игры с алгоритмом Минимакс и сохранением состояний."""

    def __init__(self, repository: GameRepository):
        self.repository = repository

    def get_next_move(self, game: CurrentGame) -> CurrentGame:
        if not self.validate_game(game):
            raise ValueError("Invalid game state: previous moves have been altered or move invalid")

        def _empty_board():
            return [[0 for _ in range(3)] for _ in range(3)]

        def _copy_board(b):
            return [row[:] for row in b]

        def _winner_label(outcome: int) -> str:
            if outcome == 1:
                return "player"
            if outcome == -1:
                return "computer"
            return "draw"

        def _winner_message(winner: str) -> str:
            if winner == "player":
                return "Вы победили! Начинаем новую игру."
            if winner == "computer":
                return "Победил компьютер. Начинаем новую игру."
            return "Ничья. Начинаем новую игру."

        board_matrix = game.board.matrix

        outcome = self._evaluate(board_matrix)
        if outcome is not None:
            winner = _winner_label(outcome)
            game.status = "finished"
            game.winner = winner
            game.new_game = True
            game.final_board = _copy_board(board_matrix)
            game.message = _winner_message(winner)

            game.board.matrix = _empty_board()
            self.repository.save_game(DomainDataMapper.to_data(game))
            return game

        best_score = float('inf')
        best_move = None
        for i in range(3):
            for j in range(3):
                if board_matrix[i][j] == 0:
                    board_matrix[i][j] = -1
                    score = self._minimax(board_matrix, 0, True)
                    board_matrix[i][j] = 0
                    if score < best_score:
                        best_score = score
                        best_move = (i, j)

        if best_move:
            board_matrix[best_move[0]][best_move[1]] = -1

        outcome = self._evaluate(board_matrix)
        if outcome is not None:
            winner = _winner_label(outcome)
            game.status = "finished"
            game.winner = winner
            game.new_game = True
            game.final_board = _copy_board(board_matrix)
            game.message = _winner_message(winner)

            game.board.matrix = _empty_board()
            self.repository.save_game(DomainDataMapper.to_data(game))
            return game

        game.status = "in_progress"
        game.winner = None
        game.new_game = False
        game.final_board = None
        game.message = None

        self.repository.save_game(DomainDataMapper.to_data(game))
        return game

    def validate_game(self, game: CurrentGame) -> bool:
        data_game = self.repository.get_game(game.id)
        if data_game is None:
            data_game = GameData(game.id, game.board.matrix)
            self.repository.save_game(data_game)
            return True

        prev_board = data_game.board.matrix
        curr_board = game.board.matrix

        prev_moves = sum(cell != 0 for row in prev_board for cell in row)
        curr_moves = sum(cell != 0 for row in curr_board for cell in row)
        if curr_moves - prev_moves != 1:
            return False

        for i in range(3):
            for j in range(3):
                if prev_board[i][j] != 0 and prev_board[i][j] != curr_board[i][j]:
                    return False
        return True

    def is_game_over(self, game: CurrentGame) -> bool:
        board = game.board.matrix
        for i in range(3):
            if abs(sum(board[i])) == 3:
                return True
            if abs(board[0][i] + board[1][i] + board[2][i]) == 3:
                return True
        if abs(board[0][0] + board[1][1] + board[2][2]) == 3:
            return True
        if abs(board[0][2] + board[1][1] + board[2][0]) == 3:
            return True
        if all(cell != 0 for row in board for cell in row):
            return True
        return False

    def _minimax(self, board, depth: int, is_maximizing: bool) -> int:
        winner = self._evaluate(board)
        if winner is not None:
            return winner

        if is_maximizing:
            best = -float('inf')
            for i in range(3):
                for j in range(3):
                    if board[i][j] == 0:
                        board[i][j] = 1  
                        value = self._minimax(board, depth + 1, False)
                        board[i][j] = 0
                        best = max(best, value)
            return best
        else:
            best = float('inf')
            for i in range(3):
                for j in range(3):
                    if board[i][j] == 0:
                        board[i][j] = -1  
                        value = self._minimax(board, depth + 1, True)
                        board[i][j] = 0
                        best = min(best, value)
            return best

    def _evaluate(self, board) -> Optional[int]:
        lines = []
        for i in range(3):
            lines.append(board[i][0] + board[i][1] + board[i][2])
            lines.append(board[0][i] + board[1][i] + board[2][i])
        lines.append(board[0][0] + board[1][1] + board[2][2])
        lines.append(board[0][2] + board[1][1] + board[2][0])
        if 3 in lines:
            return 1
        if -3 in lines:
            return -1
        if all(cell != 0 for row in board for cell in row):
            return 0
        return None
