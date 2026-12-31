class Solution:
    def tribonacci(self, n: int) -> int:
        # Tribonacci value at ith index
        dp = [0] * 3

        dp[0] = 0
        dp[1] = 1
        dp[2] = 1

        if n == 0: return dp[0]
        if n == 1 or n == 2: return dp[1]

        for idx in range(3, n+1):
            tmp = dp[0] + dp[1] + dp[2]
            dp[0] = dp[1]
            dp[1] = dp[2]
            dp[2] = tmp

        return dp[2] 

        