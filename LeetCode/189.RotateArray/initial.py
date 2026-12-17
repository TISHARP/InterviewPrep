class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        cpy = nums[:]
        for i in range(len(nums)):
            nums[i] = cpy[(i-k+len(nums))%len(nums)]
        