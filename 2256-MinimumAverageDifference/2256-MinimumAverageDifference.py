# Last updated: 12/8/2026, 10:07:18 AM
1class Solution:
2    def minimumAverageDifference(self, nums: list[int]) -> int:
3        n = len(nums)
4        right_sum = sum(nums)
5        left_sum = 0
6        min_diff = float('inf')
7        best_index = 0
8
9        for i in range(n):
10            left_sum += nums[i]
11            right_sum -= nums[i]
12
13            left_avg = left_sum // (i + 1)
14            right_avg = 0 if i == n - 1 else right_sum // (n - 1 - i)
15            diff = abs(left_avg - right_avg)
16
17            if diff < min_diff:
18                min_diff = diff
19                best_index = i
20
21        return best_index