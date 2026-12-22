class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        min_count = n+1
        rolling_sum = 0
        z = 0
        for i in range(n):
            rolling_sum+=nums[i]
            while rolling_sum>=target:
                min_count = min(min_count, i-z+1)
                rolling_sum-=nums[z]
                z+=1
        return min_count if min_count < n+1 else 0