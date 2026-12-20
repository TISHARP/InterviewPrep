class Solution:
    def romanToInt(self, s: str) -> int:
        n = len(s)
        vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        res = 0
        for i in range(n-1):
            if vals[s[i]] < vals[s[i+1]]:
                res-=vals[s[i]]
            else:
                res+=vals[s[i]]
        res+=vals[s[n-1]]
        return res