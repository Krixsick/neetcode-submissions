class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def house_robber(nums):
            second_last_house = last_house = 0
            for index in range(len(nums)):
                tmp = max(second_last_house + nums[index], last_house)
                second_last_house = last_house
                last_house = tmp
            return max(second_last_house, last_house)
        return max(house_robber(nums[:-1]), house_robber(nums[1:]))

