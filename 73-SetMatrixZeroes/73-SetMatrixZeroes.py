# Last updated: 12/29/2026, 6:35:22 PM
1class Solution:
2    def setZeroes(self, matrix: list[list[int]]) -> None:
3        """
4        Do not return anything, modify matrix in-place instead.
5        """
6        zeroinfirstcol = False
7        for row in range(len(matrix)):
8            if matrix[row][0] == 0:
9                zeroinfirstcol = True
10            for col in range(1, len(matrix[0])):
11                if matrix[row][col] == 0:
12                    matrix[row][0] = 0
13                    matrix[0][col] = 0
14
15        for row in range(len(matrix) - 1, -1, -1):
16            for col in range(len(matrix[0]) -1, 0, -1):
17                if matrix[row][0] == 0 or matrix[0][col] == 0:
18                    matrix[row][col] = 0
19            if zeroinfirstcol:
20                matrix[row][0]= 0