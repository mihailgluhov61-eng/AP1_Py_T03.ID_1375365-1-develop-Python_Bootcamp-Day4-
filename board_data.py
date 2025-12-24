from typing import List

class BoardData:
    def __init__(self, matrix: List[List[int]]):
        if len(matrix) != 3 or any(len(row) != 3 for row in matrix):
            raise ValueError("BoardData must be a 3x3 matrix")
        self.matrix = matrix

    def __repr__(self):
        return f"BoardData(matrix={self.matrix})"
