# Last updated: 12/13/2026, 9:25:42 PM
1class Solution:
2    def maxArea(self, height: list[int]) -> int:
3        ans = 0
4        i = 0
5        j = len(height) - 1
6
7        while (i < j):
8            if height[i] <= height[j]:
9                area = height[i] * (j-i)
10                i += 1
11            else:
12                area = height[j] * (j-i)
13                j -= 1
14
15            if area > ans:
16                ans = area
17                
18        return ans
19