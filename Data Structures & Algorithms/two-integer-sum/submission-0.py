class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l, r = 0, len(nums)-1

        while l<=r : 
            somme = nums[l] + nums[r]
            if somme >target:
                r -=1
            elif somme < target:
                l+=1  
            else: 
                return [l,r] 
        return False 