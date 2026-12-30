# Last updated: 12/30/2026, 8:25:20 PM
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        seen = set()
        ans = []
        for word in arr:
            if count[word] == 1:
                ans.append(word)
        if len(ans) >= k:
            res = ans[k-1]
        else:
            res = ""
        return res