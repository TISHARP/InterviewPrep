class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        mp = {}
        mp2 = {}
        w = s.split()
        if len(pattern)!=len(w):
            return False
        for i in range(len(pattern)):
            if pattern[i] in mp and mp[pattern[i]] != w[i]:
                return False
            if w[i] in mp2 and mp2[w[i]] != pattern[i]:
                return False
            mp[pattern[i]] = w[i]
            mp2[w[i]] = pattern[i]
        return True