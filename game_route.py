from flask import Blueprint, request, jsonify
from web.module.game_module import GameModule
from di.container import container
from web.model.game_dto import GameDTO

game_bp = Blueprint('game', __name__)

@game_bp.route('/game/<game_id>', methods=['POST'])
def post_game_move(game_id):
    try:
        # Парсим входящий JSON в GameDTO
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        board_data = data.get('board')
        if board_data is None:
            return jsonify({'error': 'Board data missing'}), 400
        from web.model.board_dto import BoardDTO
        board_dto = BoardDTO.from_dict(board_data)
        game_dto = GameDTO(game_id, board_dto)

        # Используем GameModule с внедрённым сервисом
        game_module = GameModule(container.service)
        updated_dto = game_module.play_move(game_dto)
        return jsonify(updated_dto.to_dict()), 200
    except Exception as e:
        # При некорректном вводе возвращаем ошибку
        return jsonify({'error': str(e)}), 400
