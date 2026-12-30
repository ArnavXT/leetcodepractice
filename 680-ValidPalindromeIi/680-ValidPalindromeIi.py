# Last updated: 12/30/2026, 8:26:56 PM
class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s)
        l,r = 0, n-1
        if s[::-1] == s:
            return True
        while l <=r:
            if s[l] != s[r]:
                skip_l = s[l + 1 : r + 1]
                skip_r = s[l : r]
                return skip_l == skip_l[::-1] or skip_r == skip_r[::-1]
            l+=1
            r-=1
        return True
        