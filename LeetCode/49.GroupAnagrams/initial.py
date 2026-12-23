class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        buckets = {}
        res = []
        for i in strs:
            if tuple(sorted(i)) in buckets:
                res[buckets[tuple(sorted(i))]].append(i)
            else:
                buckets[tuple(sorted(i))] = len(res)
                res.append([i])
        return res