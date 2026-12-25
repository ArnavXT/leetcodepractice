# Last updated: 12/25/2026, 10:35:05 PM
class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        height  = list(zip(heights,names))
        res = []
        key = sorted(height,reverse = True)
        for height,name in key:
            res.append(name)
        return res