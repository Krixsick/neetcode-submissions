class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        current_max = nums[0]
        current_min = nums[0]
        result = nums[0]

        for i in range(1, len(nums)):
            prev_max = current_max
            prev_min = current_min
            current_max = max(nums[i], prev_max * nums[i], prev_min * nums[i])
            current_min = min(nums[i], prev_max * nums[i], prev_min * nums[i])
            result = max(result, current_max)
        return result
