class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        res_len = 0

        for i in range(len(s)):
            # Case 1: Odd-length palindrome (center is a single character s[i])
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if (right - left + 1) > res_len:
                    res = s[left : right + 1]
                    res_len = right - left + 1
                left -= 1
                right += 1

            # Case 2: Even-length palindrome (center is between s[i] and s[i + 1])
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if (right - left + 1) > res_len:
                    res = s[left : right + 1]
                    res_len = right - left + 1
                left -= 1
                right += 1

        return res