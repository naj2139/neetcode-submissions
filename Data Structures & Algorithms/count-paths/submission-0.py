class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # dp[r][c] = number of unique paths from the top-left (0, 0) to cell (r, c).
        # Moves allowed: only DOWN or RIGHT.
        # So, looking backward, the last move into (r, c) came from either
        #   ABOVE    -> (r-1, c)  [moved down into this cell]
        #   the LEFT -> (r, c-1)  [moved right into this cell]
        dp = [[0] * n for _ in range(m)]

        # Base case: first row.
        # No row above, so every path into (0, c) must have come from the left.
        # Only one way: start -> right -> right -> ... -> (0, c). So 1 path.
        for c in range(n):
            dp[0][c] = 1

        # Base case: first column.
        # No column to the left, so every path into (r, 0) must have come from above.
        # Only one way: start -> down -> down -> ... -> (r, 0). So 1 path.
        for r in range(m):
            dp[r][0] = 1    
        
        for r in range(1,m):
            for c in range(1,n):
                dp[r][c] = dp[r - 1][c] + dp[r][c - 1]

        print(dp)
        return dp[m - 1][n - 1]