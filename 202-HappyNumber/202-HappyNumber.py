# Last updated: 12/31/2026, 5:31:54 PM
class Solution:
    def isHappy(self, n: int) -> bool:
        while n not in (1,4):
            n= sum(int(d)**2 for d in str(n))
        return n==1