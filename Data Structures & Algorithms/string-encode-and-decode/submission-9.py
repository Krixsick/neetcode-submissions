class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for word in strs:
            length = len(word)
            tmp = f"{length}#{word}"
            string += tmp
        return string

    def decode(self, s: str) -> List[str]:
        output = []
        length = 0
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            word = s[j + 1: j + 1 + length]
            output.append(word)
            i = j + 1 + length
        return output
