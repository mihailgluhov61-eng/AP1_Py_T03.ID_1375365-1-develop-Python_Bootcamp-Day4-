from typing import List

class BoardDTO:
    """DTO для игрового поля в JSON (матрица)."""
    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix

    def to_dict(self):
        return {'matrix': self.matrix}

    @classmethod
    def from_dict(cls, data: dict):
        return cls(matrix=data.get('matrix', []))
