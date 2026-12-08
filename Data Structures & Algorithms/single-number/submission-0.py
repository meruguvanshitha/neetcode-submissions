class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i!=j and nums[i]==nums[j]:
                    break
            else:
                return(nums[i])