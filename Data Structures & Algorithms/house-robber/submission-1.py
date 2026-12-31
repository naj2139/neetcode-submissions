class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [0] * 2
        dp[0] = 0
        dp[1] = nums[0]

        for idx in range(2, n+1):
            tmp = max(dp[1], dp[0]+nums[idx-1])
            dp[0] = dp[1]
            dp[1] = tmp

        return dp[1]