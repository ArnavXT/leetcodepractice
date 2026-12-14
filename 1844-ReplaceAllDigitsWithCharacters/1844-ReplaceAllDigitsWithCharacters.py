# Last updated: 12/14/2026, 5:01:49 PM
class Solution:
    def replaceDigits(self, s: str) -> str:
        L = list(s)
        for i in range(1,len(s),2):
            curr_digit = L[i]
            prev_char = L[i-1]
            L[i] = chr(ord(prev_char) + int(curr_digit))
        return "".join(L)