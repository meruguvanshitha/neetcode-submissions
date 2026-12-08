class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            missing =(len(nums)* (len(nums)+1))//2 -sum(nums)
            return(missing)