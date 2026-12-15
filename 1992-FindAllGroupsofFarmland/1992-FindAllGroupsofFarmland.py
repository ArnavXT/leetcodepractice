# Last updated: 12/15/2026, 9:57:16 PM
1class Solution:
2    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
3        rows, cols = len(land), len(land[0])
4        ans = []
5        for r in range(rows):
6            for c in range(cols):
7                if land[r][c] and (r == 0 or land[r-1][c] == 0) and (c==0 or land[r][c-1]==0):
8                    nc = c + 1
9                    while nc < cols and land[r][nc] == 1:
10                        nc += 1
11                    nc -=1
12                    nr = r + 1
13                    while nr < rows and land[nr][c] == 1:
14                        nr += 1
15                    nr -= 1
16                    ans.append([r, c, nr, nc])
17        return ans