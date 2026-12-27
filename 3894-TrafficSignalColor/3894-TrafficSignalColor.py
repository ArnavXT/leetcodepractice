# Last updated: 12/27/2026, 12:11:44 PM
1class Solution:
2    def trafficSignal(self, timer: int) -> str:
3        if timer  == 0:
4            return "Green"
5        elif timer == 30:
6            return "Orange"
7        elif timer > 30 and timer <= 90:
8            return "Red"
9        else:
10            return "Invalid"
11