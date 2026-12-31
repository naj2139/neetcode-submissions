class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        queue = deque()
        fresh = 0

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    queue.append((r,c,0))
                elif grid[r][c] == 1:
                    fresh += 1

        corrd = [(1,0), (-1,0), (0,1), (0,-1)]
        m = 0
        while queue:
            r,c,m = queue.popleft()
            for x, y in corrd:
                if 0 <= r+x < row and 0 <= c+y < col and grid[r+x][c+y] == 1:
                    grid[r+x][c+y] = 2
                    fresh -= 1
                    queue.append((r+x,c+y,m+1))

        return m if not fresh else -1
