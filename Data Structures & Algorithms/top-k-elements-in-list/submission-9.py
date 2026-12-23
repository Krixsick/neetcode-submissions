from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket_list = [[] for i in range(len(nums) + 1)]
        k_counter = 0
        output = []
        freqs = Counter(nums)
        for key, value in freqs.items():
            bucket_list[value].append(key)
        for i in range(len(nums), -1, -1):
            for value in bucket_list[i]:
                output.append(value)
                if len(output) == k:
                    return output
        return -1
                

