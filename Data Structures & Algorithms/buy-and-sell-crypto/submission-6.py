class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        sell = profit = 0
        # buy = float('inf')
        # for idx in range(len(prices)-1,-1,-1):
        #     if prices[idx] > sell:
        #         sell = prices[idx]
        #         buy = float('inf')
        #         continue
        #     if prices[idx] < buy:
        #         buy = prices[idx]
        #         if sell - buy > profit:
        #             profit = sell - buy

        for idx in range(len(prices)-1, -1, -1):
            sell = max(sell, prices[idx])                   
            profit = max(profit, sell - prices[idx])        
        return profit
            
            
            