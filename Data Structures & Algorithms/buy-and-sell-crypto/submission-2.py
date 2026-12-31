class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for idx in range(len(prices)):
            if idx != len(prices)-1 and max(prices[idx+1:]) - prices[idx] > profit:
                profit = max(prices[idx+1:]) - prices[idx]
        return profit
