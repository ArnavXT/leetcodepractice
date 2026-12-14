# Last updated: 12/14/2026, 5:00:30 PM
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        for x in nums:
            v = abs(x)
            if v > first:
                second = first
                first = v
            elif v > second:
                second = v
        return first * second * 100000