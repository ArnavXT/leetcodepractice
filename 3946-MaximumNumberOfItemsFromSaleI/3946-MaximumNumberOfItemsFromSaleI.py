# Last updated: 12/7/2026, 5:06:43 PM
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        m = min(p for f, p in items)
        dp = [0] * (budget + 1)

        for i in range(n):
            f,p = items[i]
            free = sum(1 for j in range(n) if i != j and items[j][0] % f == 0)
        
            for b in range(budget, p-1, -1):
                dp[b] = max(dp[b], dp[b-p] + free + 1)
        return max(dp[b] + (budget - b)//m for b in range(budget + 1))
        


