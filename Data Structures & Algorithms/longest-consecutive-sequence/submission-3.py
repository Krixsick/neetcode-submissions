class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for number in seen:
            if number + 1 in seen:
                continue
            tmp = 1
            while number - tmp in seen:
                tmp += 1
            longest = max(longest, tmp)
        return longest
