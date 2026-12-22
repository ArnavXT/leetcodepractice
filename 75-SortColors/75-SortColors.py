# Last updated: 12/22/2026, 10:50:53 PM
1class Solution:
2    def sortColors(self, nums: list[int]) -> None:
3        """
4        Do not return anything, modify nums in-place instead.
5        """
6        R = W = B = 0
7        for num in nums:
8            if num==0:
9                R+=1
10            elif num == 1:
11                W+=1
12            else:
13                B+= 1
14
15        idx = 0
16        for i in range(R):
17            nums[idx] = 0
18            idx+= 1
19        for i in range(R, R+W):
20            nums[idx] = 1
21            idx += 1
22        for i in range(R+W, R+W+B):
23            nums[idx] = 2
24            idx += 1
25