class Solution(object):
    def maxProfit(self, prices):
        return max([max(prices[prices.index(i):]) - i for i in sorted(prices)])
        
