class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])
        copy = [row[:] for row in matrix]

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    for k in range(cols):
                        copy[i][k] = 0      # toute la ligne i
                    for k in range(rows):
                        copy[k][j] = 0      # toute la colonne j

        for i in range(rows):
            for j in range(cols):
                matrix[i][j] = copy[i][j]  
        
        
        