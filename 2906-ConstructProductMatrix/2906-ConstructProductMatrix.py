# Last updated: 12/29/2026, 7:08:33 PM
1class Solution:
2    def constructProductMatrix(self, grid: List[List[int]]) -> List[List[int]]:
3        MOD = 12345
4        n, m= len(grid),len(grid[0])
5        res = [[1] * m for _ in range(n)]
6        prod = 1
7        for i in range(n):
8            for j in range(m):
9                res[i][j] = prod
10                prod = (prod * grid[i][j]) % MOD
11        prod = 1
12        for i in range(n - 1, -1, -1):
13            for j in range(m - 1, -1, -1):
14                res[i][j] = (res[i][j] * prod) % MOD
15                prod = (prod * grid[i][j]) % MOD
16        return res