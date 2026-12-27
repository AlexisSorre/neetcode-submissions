#fast and slow pointers
class Solution:
    def isHappy(self, n: int) -> bool:
        slow = n
        fast = self.sumOfSquares(n)

        while fast != 1 and slow != fast:
            slow = self.sumOfSquares(slow)
            fast = self.sumOfSquares(self.sumOfSquares(fast))

        return fast == 1

    def sumOfSquares(self, n: int) -> int:
        res=0
        for m in str(n):
            res+= int(m)**2
            n = res 
        return n 
        