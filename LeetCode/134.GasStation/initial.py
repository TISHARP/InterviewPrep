class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n = len(gas)
        rsum = 0
        rcost = 0
        z = 0
        i = 0
        while i < n+z:
            rsum+=gas[i%n]
            rcost+=cost[i%n]
            while rsum<rcost and z < n:
                rsum-=gas[z]
                rcost-=cost[z]
                z+=1
            i+=1
        if z == n:
            return -1
        return z