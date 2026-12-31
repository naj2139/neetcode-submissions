class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row = len(board)
        col = len(board[0])
        visited = set()

        def dfs(r,c,track):
            visited.add((r,c))
            track.append((r,c))
            corrd = [(1,0), (-1,0), (0,1), (0,-1)]
            for x,y in corrd:
                if 0 <= r+x < row and 0 <= c+y < col \
                and (r+x,c+y) not in visited and board[r+x][c+y] == "O":
                    dfs(r+x,c+y,track)

        def helper(track):
            for x,y in track:
                if x-1 == -1 or y-1 == -1 or x+1 == row or y+1 == col:
                    return

            for x,y in track:
                board[x][y] = "X"

        for r in range(row):
            for c in range(col):
                if (r,c) not in visited and board[r][c] == "O":
                    track = []
                    dfs(r,c,track)
                    helper(track)
                    
