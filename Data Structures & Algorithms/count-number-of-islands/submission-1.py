class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        visited = set()
        count = 0

        def helper(r, c):
            
            if grid[r][c] == "0":
                return
            
            visited.add((r,c))
            corr = [(1,0), (-1,0), (0,1), (0,-1)]
            for x,y in corr:
                if (0 <= r+x < row) and (0 <= c+y < col) and \
                (r+x,c+y) not in visited and grid[r+x][c+y] == "1":
                    helper(r+x,c+y)


        for r in range(row):
            for c in range(col):
                if (r,c) not in visited and grid[r][c] == "1":
                    helper(r,c)
                    count += 1

        return count