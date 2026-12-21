class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1:
            return s
        buckets = [[] for _ in range(numRows)]
        direction = 1
        y = 0
        for i in range(len(s)):
            buckets[y].append(s[i])
            y+=direction
            if y==numRows:
                direction*=-1
                y+=2*direction
            if y==0:
                direction*=-1
        return "".join("".join(x) for x in buckets)