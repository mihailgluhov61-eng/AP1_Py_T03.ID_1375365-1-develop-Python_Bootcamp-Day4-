from flask import Flask
from web.route.game_route import game_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(game_bp)
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)  # По умолчанию запускается на http://localhost:5000
