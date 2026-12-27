class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums.sort()
        l,r=0,len(nums)-1

        while l<r:
            sum =nums[l] + nums[r]
            if sum==target:
                return [l,r]
            elif sum>target:
                r-=1
            else :
                l+=1
        return False
