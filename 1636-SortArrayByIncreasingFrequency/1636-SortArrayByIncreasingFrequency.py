# Last updated: 12/30/2026, 8:25:40 PM
class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        count = Counter(nums)
        freq =  sorted(nums, key = lambda x : (count[x],-x))
        return freq