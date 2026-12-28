#brute force
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])
        copy = [[matrix[r][c] for c in range(cols)] for r in range(rows)]

        for r in range(rows):
            for c in range(cols):
                matrix[r][c]=copy[c][r]

        for row in matrix: 
            row.reverse()