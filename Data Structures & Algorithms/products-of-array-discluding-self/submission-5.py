class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        pre = [1] * n
        running = 1

        for i in range(1, n):
            pre[i] = nums[i-1] * pre[i-1] 

        for j in range(n-1, -1, -1):
            res[j] = pre[j] * running
            running *= nums[j]
        
        return res