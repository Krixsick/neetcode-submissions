class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
            left_total = 1
            left = [1] + [
                (left_total := left_total * num)
                for num in nums[:-1]
            ]

            right_total = 1
            right = [1] + [
                (right_total := right_total * nums[ind])
                for ind in range(len(nums) - 1, 0, -1)
            ]

            right.reverse()
            output = []
            for index in range(len(nums)):
                output.append(left[index] * right[index])
            return output
                    