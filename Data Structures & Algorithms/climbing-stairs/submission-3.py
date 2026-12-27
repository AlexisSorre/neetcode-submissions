class Solution:
    def climbStairs(self, n: int) -> int:
        def dfs(i):
            if i == n : 
                return 1 
            elif i > n :
                return O 
            else: 
                return dfs(i+1)+dfs(i+2)