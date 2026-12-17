class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 3:
            return n
        k = 2
        pprev = nums[0]
        prev = nums[1]
        for i in range(k,n):
            if not nums[i]==prev or not nums[i]==pprev:
                pprev = prev
                prev = nums[i]
                nums[k] = nums[i]
                k+=1
            else:
                pprev = prev
                prev = nums[i]
                
        return k