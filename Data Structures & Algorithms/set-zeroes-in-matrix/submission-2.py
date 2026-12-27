#brute force
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])
        copy = [[matrix[r][c] for c in range(cols)] for r in range(rows)]

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    for k in range(cols):
                        copy[i][k] = 0     
                    for k in range(rows):
                        copy[k][j] = 0      

        for i in range(rows):
            for j in range(cols):
                matrix[i][j] = copy[i][j]  
        
        
        