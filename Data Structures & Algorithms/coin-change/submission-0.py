#recursion
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        def dfs(amount):
            if amount ==0:
                return 0 
            res=1e9

            for coin in coins:
                if amount -coin >=0:
                    res = min(res,1+dfs(amount-coin))
            return res 
        
        miniCoins = dfs(amount)
        return -1 if miniCoins >=1e9 else miniCoins

            

        