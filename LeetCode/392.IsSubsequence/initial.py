class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s=="":
            return True
        z = 0
        for i in t:
            if i==s[z]:
                z+=1
                if z==len(s):
                    return True
        return False