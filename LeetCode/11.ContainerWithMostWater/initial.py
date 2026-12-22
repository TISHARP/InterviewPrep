class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        max_water = 0
        l = 0
        r = n-1
        while l < r:
            max_water = max(max_water, min(height[l],height[r])*(r-l))
            if height[l]>height[r]:
                r-=1
            else:
                l+=1
        return max_water