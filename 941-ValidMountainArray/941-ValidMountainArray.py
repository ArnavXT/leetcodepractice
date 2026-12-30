# Last updated: 12/30/2026, 11:32:48 PM
1class Solution:
2    def validMountainArray(self, arr: list[int]) -> bool:
3        n = len(arr)
4        l,r = 0, n-1
5        if n < 3:
6            return False
7        while l < n - 1 and arr[l] < arr[l + 1]:
8            l += 1
9        while r > 0 and arr[r] < arr[r - 1]:
10            r -= 1     
11        return l == r and 0 < l < n - 1
12