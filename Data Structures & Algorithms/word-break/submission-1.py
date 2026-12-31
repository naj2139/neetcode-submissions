class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        tracker = [0]
        dp = [False] * (n+1)
        dp[0] = True

        for idx in range(1,n+1):
            for t in tracker:
                if t < idx and s[t:idx] in wordDict:
                    tracker.append(idx)
                    dp[idx] = True
                    break

        return dp[n]
