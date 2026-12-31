class Solution:
    def climbStairs(self, n: int, memo={}) -> int:
        # Number of distinct ways to climb step i
        dp = [0] * (n+1)
        dp[0] = 1
        dp[1] = 1

        for idx in range(2, n+1):
            dp[idx] = dp[idx-1] + dp[idx-2]
        
        return dp[n]