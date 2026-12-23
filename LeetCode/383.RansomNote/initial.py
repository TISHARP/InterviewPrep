from collections import Counter

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        s = Counter(magazine)
        for i in ransomNote:
            if i not in s:
                return False
            if s[i] == 0:
                return False
            s[i]-=1
        return True