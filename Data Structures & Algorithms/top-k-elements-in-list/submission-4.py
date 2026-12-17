class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        seen = {}
        res = []
        for i in nums:
            seen[i] = seen.get(i,0)+1
        sorted_seen = sorted(seen.items(), key = lambda x: x[1], reverse = True)

        for num, count in sorted_seen[:k]:
            res.append(num)
        return res