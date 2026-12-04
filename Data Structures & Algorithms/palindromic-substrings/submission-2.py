class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def palindrome(l, r):
            nonlocal res
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

        for index in range(len(s)):
            odd = palindrome(index, index)
            even = palindrome(index, index + 1)
        return res