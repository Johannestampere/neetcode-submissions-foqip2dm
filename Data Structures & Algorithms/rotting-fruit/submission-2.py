class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minTime = 0
        freshCount = 0

        # if the queue is empty in the end, but there's still a fresh fruit,
        # return -1, else return minTime

        q = deque()

        # set up queue of initial rotten fruits
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    q.append((r, c))
                if grid[r][c] == 1:
                    freshCount += 1


        while q and freshCount > 0:
            for _ in range(len(q)):
                cur = q.popleft()
                for delta in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    if cur[0] + delta[0] >= len(grid) or cur[0] + delta[0] < 0 or cur[1] + delta[1] >= len(grid[0]) or cur[1] + delta[1] < 0:
                        continue
                    if grid[cur[0] + delta[0]][cur[1] + delta[1]] == 1:
                        grid[cur[0] + delta[0]][cur[1] + delta[1]] = 2
                        q.append((cur[0] + delta[0], cur[1] + delta[1]))
                        freshCount -= 1
            minTime += 1
        
        if freshCount == 0:
            return minTime
        else:
            return -1

        

        