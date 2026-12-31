class Solution:
    def numDecodings(self, s: str) -> int:

        if len(s) == 0 or s[0] == "0":
            return 0

        n = len(s)
        dp = [0] * (n+1)
        dp[0] = 1
        dp[1] = 1

        for idx in range(2, n+1):
            if s[idx-1] != "0":
                dp[idx] += dp[idx-1]

            if 10 <= int(s[idx-2:idx]) <= 26:
                dp[idx] += dp[idx-2]

        return dp[n]