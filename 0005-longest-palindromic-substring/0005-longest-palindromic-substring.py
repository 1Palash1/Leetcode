class Solution(object):
    def longestPalindrome(self, s):
        if s == s[::-1]:
            return s
        start, size = 0, 1
        for i in range(1, len(s)):
            l, r = i - size, i + 1
            if l >= 1 and s[l - 1] == s[i] and s[l - 1:r] == s[l - 1:r][::-1]:
                start, size = l - 1, size + 2
            elif s[l] == s[i] and s[l:r] == s[l:r][::-1]:
                start, size = l, size + 1
        return s[start:start + size]