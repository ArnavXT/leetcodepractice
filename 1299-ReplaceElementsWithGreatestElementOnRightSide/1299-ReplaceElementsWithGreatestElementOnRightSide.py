# Last updated: 12/30/2026, 8:26:17 PM
class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        m = -1
        for i in range(len(arr) -1, -1 ,-1):
            if arr[i] > m:
                arr[i], m = m, arr[i]
            else: 
                arr[i] = m
        return arr