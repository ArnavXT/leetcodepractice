# Last updated: 12/30/2026, 8:26:58 PM
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses <= 0:
            return 1
        elif n == 1:
            return 2
        elif n == 2 and presses == 1:
            return 3
        elif n == 2 or presses == 1:
            return 4
        elif presses == 2:
            return 7
        elif presses > 2:
            return 8