class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        v, c = nums[0], 1
        for i in range(1,len(nums)):
            if c==0:
                c+=1
                v = nums[i]
            elif v==nums[i]:
                c+=1
            else:
                c-=1
        return v