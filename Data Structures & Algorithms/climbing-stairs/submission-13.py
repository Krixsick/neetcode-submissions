class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        elif n == 2:
            return 2
        second_last_step = 1
        last_step = 2

        for number in range(3, n + 1):
            tmp = second_last_step + last_step
            second_last_step = last_step
            last_step = tmp
        return last_step