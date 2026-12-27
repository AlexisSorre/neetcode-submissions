class Solution:
    def isHappy(self, n: int) -> bool:
        if n == 1:
            return True
        if n == 4:
            return False

        res = 0
        for c in str(n):
            res += int(c) ** 2
        return self.isHappy(res)