# Last updated: 1/2/2027, 12:01:30 PM
1class Solution:
2    def secondHighest(self, s: str) -> int:
3        digits = {int(char) for char in s if char.isdigit()}
4        if len(digits) < 2:
5            return -1
6        sorted_gits = sorted(digits)
7        return sorted_gits[-2]