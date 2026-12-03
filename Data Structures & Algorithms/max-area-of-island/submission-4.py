class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        max_so_far = 0

        visited = set()
        myqueue = deque()

        xlen = len(grid)
        ylen = len(grid[0])
        for i in range(len(grid)):

            for j in range(len(grid[0])):

                if grid[i][j] == 1 and (i, j) not in visited:

                    myqueue.append((i, j))
                    visited.add((i, j))

                    result = 0
                    while myqueue:
                        
                        result += 1
                        x, y = myqueue.pop()

                        for a,b in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:

                            if a >= 0 and a < xlen and b >= 0 and b < ylen and grid[a][b] == 1 and (a,b) not in visited and grid[a][b] != 0:

                                visited.add((a,b))
                                myqueue.append((a, b))
                            else:
                                continue
                    
                    if result > max_so_far:
                        max_so_far = result
                    # max_so_far = max(max_so_far, result)
        

        return max_so_far







        