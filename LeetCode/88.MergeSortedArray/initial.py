class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        cpy = nums1[:m]
        l = 0
        r = 0
        for i in range(m+n):
            if l>=m:
                nums1[i] = nums2[r]
                r+=1
            elif r>=n or cpy[l] <= nums2[r]:
                nums1[i] = cpy[l]
                l+=1
            else:
                nums1[i] = nums2[r]
                r+=1
