class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        A=[]
        seen =set()

        for i in range(n):
            for j in range(i+1,n):
                for h in range(j+1,n):
                    if nums[i]+nums[j]+nums[h] ==0:
                        triplet = tuple(sorted([nums[i], nums[j], nums[h]]))
                        if triplet not in seen: 
                            seen.add(triplet)
                            A.append([nums[i], nums[j], nums[h]])
        return A
        