class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index in range(len(nums)):
            missing = target - nums[index]
            if missing in seen:
                return [seen[missing], index]
            seen[nums[index]] = index
        return -1