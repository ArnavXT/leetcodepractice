# Last updated: 12/30/2026, 8:27:32 PM
class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        n = len(s)
        l, r = 0,n-1
        for i in range(n//2):
            temp = s[l]
            s[l] = s[r]
            s[r] = temp
            l += 1
            r -= 1