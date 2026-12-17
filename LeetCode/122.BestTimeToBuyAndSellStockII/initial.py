class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        b = prices[0]
        total_profit = 0
        max_profit = 0
        for i in range(1,n):
            max_profit = max(max_profit, prices[i]-b) #Most profit we can make if we sell now
            if prices[i] < prices[i-1]: #If the price ever drops that means we should have sold previously.
                total_profit+=max_profit #Collect the max profit we could have made
                b = prices[i]#Since it's dropped, we buy here
                max_profit = 0#Reset the max profit we could made so far with this new run.
        return total_profit + max_profit