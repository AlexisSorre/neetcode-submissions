class Solution:
    def isValid(self, s: str) -> bool:
        left, right = 0, len(s)-1
        while left < right :
            pairs = {'(': ')', '[': ']', '{': '}'}
            if s[right] != pairs.get(s[left]):
                return False 
            else : 
                left +=1
                right -=1

        return True 
        