class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        


        visited = set()

        queue = deque()

        rlen = len(grid)
        clen = len(grid[0])

        count = 0
        for r in range(len(grid)):

            for c in range(len(grid[0])):

                if grid[r][c] == "1" and (r,c) not in visited:

                    queue.append(([r,c]))

                    visited.add((r,c))

                    count += 1

                    while queue:
                        x, y = queue.popleft()

                        for i, j in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:

                            if i >= 0 and i < rlen and j >= 0 and j < clen and grid[i][j] == "1" and (i, j) not in visited:

                                queue.append(([i, j]))

                                visited.add((i, j))


        return count        



