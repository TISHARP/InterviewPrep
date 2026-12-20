class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        z = 0
        n = len(nums)
        prod = 1
        for i in range(n):
            if nums[i] == 0:
                z+=1
            else:
                prod*=nums[i]
        if z>1:
            return [0]*n
        elif z==1:
            for i in range(n):
                if nums[i]!=0:
                    nums[i] = 0
                else:
                    nums[i] = prod
        else:
            for i in range(n):
                nums[i] = prod//nums[i]
        return nums