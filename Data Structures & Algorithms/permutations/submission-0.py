class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
 
        for n in nums:
            res = [
                p[:i] + [n] + p[i:]
                for p in res
                for i in range(len(p) + 1)
            ]
 
        return res
