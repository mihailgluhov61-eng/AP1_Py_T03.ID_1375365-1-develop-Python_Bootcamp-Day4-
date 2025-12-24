import json
import os
import requests

import sys

GAME_ID = sys.argv[1] if len(sys.argv) > 1 else "11111111-1111-1111-1111-111111111111"
STATE_FILE = sys.argv[2] if len(sys.argv) > 2 else "client_test.json"
URL = f"http://127.0.0.1:5000/game/{GAME_ID}"



def load_board():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            matrix = data.get("matrix")
            if matrix:
                return matrix

    # Стартовое поле 
    return [
        [1, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]


def matrix_to_pretty_numeric(matrix):
    return "\n".join(str(row) for row in matrix)


def matrix_to_pretty_symbols(matrix):
    symbols = {1: "X", -1: "O", 0: "."}
    return "\n".join(" ".join(symbols[c] for c in row) for row in matrix)


def save_board(matrix):
    data = {
        "matrix": matrix,
        "pretty": matrix_to_pretty_numeric(matrix),
        "pretty_symbols": matrix_to_pretty_symbols(matrix),
    }
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def pretty_print(matrix):
    print(matrix_to_pretty_symbols(matrix))


def main():
    matrix = load_board()

    payload = {"board": {"matrix": matrix}}
    resp = requests.post(URL, json=payload)

    print("Status:", resp.status_code)

    if resp.status_code != 200:
        print(resp.text)
        return

    data = resp.json()

    # 1) Если игра закончилась — покажем финальную доску из final_board
    if data.get("new_game") and data.get("final_board"):
        print("\nИгра завершена:", data.get("message", ""))
        final_matrix = data["final_board"]["matrix"]
        print("\nФинальная доска:")
        pretty_print(final_matrix)

        input("\nНажми Enter, чтобы начать новую игру (поле будет сброшено)...")

    # 2) После этого работаем с текущей доской 
    new_matrix = data["board"]["matrix"]
    print("\nТекущее поле:")
    pretty_print(new_matrix)

    save_board(new_matrix)
    print(f"\nПоле сохранено в {STATE_FILE}")


if __name__ == "__main__":
    main()
