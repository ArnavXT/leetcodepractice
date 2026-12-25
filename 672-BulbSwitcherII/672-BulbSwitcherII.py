# Last updated: 12/25/2026, 4:02:28 PM
1class Solution:
2    def flipLights(self, n: int, presses: int) -> int:
3        if presses <= 0:
4            return 1
5        elif n == 1:
6            return 2
7        elif n == 2 and presses == 1:
8            return 3
9        elif n == 2 or presses == 1:
10            return 4
11        elif presses == 2:
12            return 7
13        elif presses > 2:
14            return 8
15        else:
16            return(int(sqrt(n)))