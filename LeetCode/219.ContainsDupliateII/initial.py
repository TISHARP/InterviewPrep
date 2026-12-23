class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        mp = {}
        for idx, i in enumerate(nums):
            if i in mp and idx-mp[i] <= k:
                return True
            mp[i] = idx
        return False