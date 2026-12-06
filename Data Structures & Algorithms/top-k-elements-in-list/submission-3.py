class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # return(sorted(set(nums), key=nums.count, reverse=True))[:k]
        d = {}
        for n in nums:
            d[n] = d.get(n, 0) + 1
        return sorted(d, key=d.get, reverse=True)[:k]
       
