class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mp = {}
        mp2 = {}
        for i in range(len(s)):
            if s[i] in mp and mp[s[i]] != t[i]:
                return False
            if t[i] in mp2 and mp2[t[i]] != s[i]:
                return False
            mp[s[i]] = t[i]
            mp2[t[i]] = s[i]
        return True