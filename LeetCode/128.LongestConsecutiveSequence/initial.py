class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        contains = set(nums)
        res = 0
        for n in contains:
            if n - 1 not in contains:
                length = 1

                while n + length in contains:
                    length += 1

                res = max(res, length)

        return res