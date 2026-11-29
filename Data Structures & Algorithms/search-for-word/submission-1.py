
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()
        ROWS, COLS = len(board), len(board[0])

        def backtrack(row, col, index):
            if not (0 <= row < ROWS and 0 <= col < COLS):
                return False
            if (row, col) in visited:
                return False
            if board[row][col] != word[index]:
                return False
            if index == len(word) -1:
                return True
            visited.add((row, col))
            found = (
                backtrack(row + 1, col, index + 1)
                or backtrack(row - 1, col, index + 1)
                or backtrack(row, col + 1, index + 1)
                or backtrack(row, col - 1, index + 1)
            )
            visited.remove((row, col))
            return found

        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == word[0]:
                    if backtrack(row, col, 0):
                        return True
        return False
                    
        
