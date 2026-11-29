class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        second_last_stair, last_stair = cost[0], cost[1]
        total = 0
        for number in range(2, len(cost)):
            total = cost[number] + min(second_last_stair, last_stair)
            second_last_stair = last_stair
            last_stair = total
        return min(last_stair, second_last_stair)