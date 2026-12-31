class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time compexity: O(n2)
        # profit = 0
        # for idx in range(len(prices)):
        #     if idx != len(prices)-1 and max(prices[idx+1:]) - prices[idx] > profit:
        #         profit = max(prices[idx+1:]) - prices[idx]
        # return profit

        profit = 0
        maxPrice = prices[-1]

        for idx in range(len(prices)-2, -1, -1):
            maxPrice = max(maxPrice, prices[idx+1])
            profit = max(profit, maxPrice - prices[idx])

        return profit
