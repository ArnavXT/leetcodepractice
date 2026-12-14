# Last updated: 12/14/2026, 5:01:25 PM
class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        nums= set(nums)
        return len(set(int(str(x)[::-1]) for x in nums)|nums)