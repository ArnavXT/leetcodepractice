# Last updated: 12/30/2026, 8:28:04 PM
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_p = 1
        min_p = 1
        res = nums[0]
        for n in nums:
            temp = n * max_p
            max_p = max(temp, min_p * n, n)
            min_p = min(temp, min_p * n,n)
            res = max(res, max_p)
        return res