class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        visited = set()
        
        count = 0
        def helper(r,c):
            
            nonlocal count
            visited.add((r,c))
            count += 1

            corrd = [(1,0), (-1,0), (0,1), (0,-1)]
            for x,y in corrd:
                if 0 <= r+x < row and 0 <= c+y < col and \
                (r+x,c+y) not in visited and grid[r+x][c+y] == 1:
                    helper(r+x,c+y)

        maxCount = 0
        for r in range(row):
            for c in range(col):
                if (r,c) not in visited and grid[r][c] == 1:
                    helper(r,c)
                    maxCount = max(maxCount, count)
                    count = 0
        
        return maxCount
        