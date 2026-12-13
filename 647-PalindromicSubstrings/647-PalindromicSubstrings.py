# Last updated: 12/13/2026, 9:33:29 PM
1class Solution:
2    def countSubstrings(self, s: str) -> int:
3        count = 0
4        for i in range(len(s)):
5            for left, right in ((i, i), (i, i + 1)):
6                while left >= 0 and right < len(s) and s[left] == s[right]:
7                    count += 1
8                    left -= 1
9                    right += 1
10        return count
11