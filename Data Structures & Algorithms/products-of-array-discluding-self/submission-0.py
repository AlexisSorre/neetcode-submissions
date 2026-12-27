class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        list=[]
        for i in range(n):
            res=1
            for j in range(n):
                if j==i:
                    continue 
                else:
                    res= nums[j]*res
            list.append(res)
        return list 