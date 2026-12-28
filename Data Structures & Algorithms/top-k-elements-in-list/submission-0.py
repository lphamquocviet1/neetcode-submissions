class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            seen[nums[i]] = seen.get(nums[i],[])+[i]

        res = []
        for i in seen:
            res.append(seen[i])
        resu = []
        p = sorted(res , key = len, reverse = True)[:k]
        for key, value in seen.items():
            if value in p:
                resu.append(key)
        
        return resu
            