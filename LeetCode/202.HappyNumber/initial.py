class Solution:
    def isHappy(self, n: int) -> bool:
        for i in range(10):
            n = sum([int(x)**2 for x in list(str(n))])
        return n==1