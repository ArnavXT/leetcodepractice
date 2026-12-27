# Last updated: 12/27/2026, 12:18:21 PM
1class Solution:
2    def canMakeSubsequence(self, s: str, t: str) -> bool:
3        a = b = 0
4        n = len(s)
5        for c in t:
6            if c == s[a]:
7                a += 1
8            a = max(a, b + 1)
9            if c == s[b]:
10                b += 1
11            if a == n:
12                return True
13        return False