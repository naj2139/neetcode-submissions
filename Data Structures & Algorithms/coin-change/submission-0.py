class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = amount
        # min number of coins to represent ith amount
        dp = [float('inf')] * (n+1)
        dp[0] = 0

        for idx in range(1, n+1):
            for c in coins:
                if c <= idx:
                    dp[idx] = min(dp[idx], dp[idx-c]+1)

        return dp[n] if dp[n] != float("inf") else -1