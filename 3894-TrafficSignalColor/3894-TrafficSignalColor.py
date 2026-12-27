# Last updated: 12/27/2026, 12:13:40 PM
1class Solution:
2    def trafficSignal(self, timer: int) -> str:
3        if timer  == 0: return "Green"
4        elif timer == 30: return "Orange"
5        elif timer > 30 and timer <= 90: return "Red"
6        return "Invalid"
7