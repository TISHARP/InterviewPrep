class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        for i in range(200):
            if i >= len(strs[0]):
                return strs[0]
            v = strs[0][i]
            for j in strs:
                if i >= len(j):
                    return j
                if j[i]!=v:
                    return strs[0][:i]
        return strs[0]