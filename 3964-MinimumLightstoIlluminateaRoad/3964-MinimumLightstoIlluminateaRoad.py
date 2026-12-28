# Last updated: 12/29/2026, 12:01:00 AM
1class Solution:
2    def minLights(self, lights: list[int]) -> int:
3        n = len(lights)
4        diff = [0] * (n + 1)
5
6        for i, v in enumerate(lights):
7            if v > 0:
8                diff[max(0, i - v)] += 1
9                diff[min(n, i + v + 1)] -= 1
10        diff[n] += 1
11
12        is_lit = 0
13        seg_len = 0
14        ans = 0
15        for d in diff:
16            is_lit += d
17
18            if is_lit > 0:
19                ans += (seg_len + 2) // 3
20                seg_len = 0
21            else:
22                seg_len += 1
23
24        return ans