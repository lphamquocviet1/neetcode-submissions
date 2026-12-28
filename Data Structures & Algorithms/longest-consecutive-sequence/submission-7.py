class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        arr = set(nums)
        res = []
        count = 1
        for num in arr:
            if num - 1 in arr:
                continue
            else:
                while num + 1 in arr:
                    count += 1
                    num += 1
                res.append(count)
                count = 1
                    
        return max(res)