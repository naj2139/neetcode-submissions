class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        # cost to reach ith step, not including the cost
        dp = [0] * 2

        # Start here no cost, till now
        dp[0] = 0 
        dp[1] = 0

        for idx in range(2, n+1):
            tmp = min(dp[1] + cost[idx-1], dp[0] + cost[idx-2])
            dp[0] = dp[1]
            dp[1] = tmp

        return dp[1]