# Last updated: 12/30/2026, 10:44:08 PM
1class Solution:
2    def findPeakElement(self, nums: list[int]) -> int:
3        n = len(nums)
4        l = 0
5        r = n - 1
6        while l < r:
7            mid = (l + r) // 2
8            if nums[mid] > nums[mid + 1]:
9                r = mid
10            else:
11               l = mid + 1
12        return l
13