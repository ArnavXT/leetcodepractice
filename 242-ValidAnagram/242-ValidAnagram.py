# Last updated: 12/14/2026, 4:59:59 PM
1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3        if len(s) != len(t):
4            return False
5        counts = {}
6        for ch in s:
7            counts[ch] = counts.get(ch, 0) + 1
8        for ch in t:
9            if ch not in counts or counts[ch] == 0:
10                return False
11            counts[ch] -= 1
12        return True
13