# Last updated: 12/30/2026, 7:57:17 PM
1class Solution:
2    def kthDistinct(self, arr: list[str], k: int) -> str:
3        count = Counter(arr)
4        seen = set()
5        ans = []
6        for word in arr:
7            if count[word] == 1:
8                ans.append(word)
9        if len(ans) >= k:
10            res = ans[k-1]
11        else:
12            res = ""
13        return res