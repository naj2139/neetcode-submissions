class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        row = len(obstacleGrid)
        col = len(obstacleGrid[0])

        dp = []
        for r in range(row):
            dp.append([0] * col)

        for r in range(row):
            if obstacleGrid[r][0] == 1:
                break
            dp[r][0] = 1

        for c in range(col):
            if obstacleGrid[0][c] == 1:
                break
            dp[0][c] = 1

        for r in range(1, row):
            for c in range(1, col):
                if obstacleGrid[r][c] == 1:
                    dp[r][c] = 0
                    continue
                dp[r][c] = dp[r][c-1] + dp[r-1][c] 

        return dp[row-1][col-1]