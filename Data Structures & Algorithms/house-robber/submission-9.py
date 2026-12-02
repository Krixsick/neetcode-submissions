class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        second_last_house, last_house = nums[0], max(nums[0], nums[1])
        for index in range(2, len(nums)):
            tmp = max(second_last_house + nums[index], last_house)
            second_last_house = last_house
            last_house = tmp
        return max(second_last_house, last_house)