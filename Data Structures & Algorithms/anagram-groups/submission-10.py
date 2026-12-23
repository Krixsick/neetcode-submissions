from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for word in strs:
            tmp = [0] * 26
            for character in word:
                tmp[ord(character) - ord('a')] += 1
            tmp = tuple(tmp)
            result[tmp].append(word)
        return list(result.values())