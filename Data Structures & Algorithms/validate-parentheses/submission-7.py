class Solution:
    def isValid(self, s: str) -> bool:
        seen = {"}": "{", "]": "[", ")": "("}
        stack = []
        for parentheses in s:
            if parentheses in seen and stack:
                if stack[-1] == seen[parentheses]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(parentheses)
        return not stack
