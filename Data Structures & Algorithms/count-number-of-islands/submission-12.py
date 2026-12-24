class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [[1,0], [-1,0], [0,1], [0,-1]]
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0

        def dfs(row, col):
            visited.add((row, col))
            for dr, dc in DIRECTIONS:
                new_row, new_col = row + dr, col + dc
                if not (0 <= new_row < ROWS and 0 <= new_col < COLS):
                    continue
                if grid[new_row][new_col] == "1" and (new_row, new_col) not in visited:
                    dfs(new_row, new_col)
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == "1" and (row, col) not in visited:
                    dfs(row, col)
                    islands += 1
        return islands

