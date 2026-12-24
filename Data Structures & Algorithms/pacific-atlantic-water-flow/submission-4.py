class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        DIRECTIONS = [[1,0],[-1,0], [0,1], [0,-1]]
        ROWS, COLS = len(heights), len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(row, col, visited):
            visited.add((row, col))
            for dr, dc in DIRECTIONS:
                new_row, new_col = dr + row, dc + col
                if not (0 <= new_row < ROWS and 0 <= new_col < COLS):
                    continue
                if (new_row, new_col) in visited:
                    continue
                if heights[new_row][new_col] >= heights[row][col]:
                    dfs(new_row, new_col, visited)
        for col in range(COLS):
            dfs(0, col, pacific)
            dfs(ROWS - 1, col, atlantic)

        for row in range(ROWS):
            dfs(row, 0, pacific)
            dfs(row, COLS - 1, atlantic)
        
        result = []

        for row in range(ROWS):
            for col in range(COLS):
                if (row, col) in pacific and (row, col) in atlantic:
                    result.append([row, col])

        return result
