class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        r, c = len(grid), len(grid[0])

        def traverse(i, j):
            if i >= r or i < 0 or j >= c or j < 0:
                return

            if grid[i][j] == '0':
                return

            grid[i][j] = '0'

            traverse(i + 1, j)
            traverse(i - 1, j)
            traverse(i, j + 1)
            traverse(i, j - 1)
        
        for i in range(r):
            for j in range(c):
                if grid[i][j] == '1':
                    count += 1
                    traverse(i, j)
        
        return count

            