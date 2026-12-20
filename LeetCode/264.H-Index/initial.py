from collections import defaultdict

class Solution:
    def hIndex(self, citations: list[int]) -> int:
        c = defaultdict(int)
        for i in citations:
            c[i]+=1
        m = 0
        for i in range(1000,0,-1):
            if c[i]+m>=i:
                return i
            m+=c[i]
        return 0