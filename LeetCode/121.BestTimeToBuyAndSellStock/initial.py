class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        b = prices[0]
        max_profit = 0
        for i in range(n):
            max_profit = max(max_profit, prices[i] - b) # basically what is the max profit if we sold now (sell now vs lowest buy)
            b = min(prices[i],b)
        return max_profit
