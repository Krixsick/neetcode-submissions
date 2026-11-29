class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        elif n == 2:
            return 2
        second_last, last = 1, 2
        for num in range(3, n + 1):
            total = second_last + last
            second_last = last
            last = total
        return last