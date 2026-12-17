class Solution:
    def canJump(self, nums: list[int]) -> bool:
        mj = nums[0]
        i = 1
        while i < len(nums):
            if mj==0:
                return False
            mj-=1
            mj = max(nums[i],mj)
            i+=1
        return True