class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        max_reach = nums[0]
        c= 0
        cur_end = 0
        i = nums[0]
        if n==1:
            return 0
        if nums[0] >=n-1:
            return 1
        for i in range(n-1):
            max_reach = max(max_reach, i+nums[i])
            if i == cur_end:
                c += 1
                cur_end = max_reach
                if cur_end >= n - 1:
                    break
        return c