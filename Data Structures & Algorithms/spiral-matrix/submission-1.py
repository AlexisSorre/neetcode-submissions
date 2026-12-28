class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        top, down = 0 , len(matrix)-1
        left, right = 0 ,len(matrix[0])-1

        res = []

        while top<=down and left<=right:
            for c in range(left,right+1):
                res.append(matrix[top][c])
            top+=1

            for r in range(top,down+1):
                res.append(matrix[r][right])
            right-=1

            if top<=down:
                for c in range(right, left-1,-1):
                    res.append(matrix[down][c])
                down-=1
            if left<=right:
                for r in range(down, top-1,-1):
                    res.append(matrix[r][left])
                left+=1
        return res
            