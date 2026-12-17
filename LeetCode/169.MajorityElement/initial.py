from collections import Counter

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counts = Counter(nums)
        v = 0
        c = 0
        for i in counts:
            if counts[i] > c:
                v = i
                c = counts[i]
        return v