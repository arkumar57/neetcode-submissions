class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        p_que = deque()
        p_seen = set()

        a_que = deque()
        a_seen = set()

        m = len(heights)
        n = len(heights[0])

        for i in range(m):

            p_que.append((i, 0))
            p_seen.add((i, 0))
        
        for j in range(1, n):

            p_que.append((0,j))
            p_seen.add((0, j))
        
        for a in range(m):

            a_que.append((a, n - 1))
            a_seen.add((a, n - 1))
        
        for b in range(n - 1):

            a_que.append((m - 1, b))
            a_seen.add((m - 1, b))


        def get_coords(que, seen):

            while que:

                x, y = que.popleft()

                for c,d in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:

                    if 0<= c < m and 0 <= d < n and heights[c][d] >= heights[x][y] and (c, d) not in seen:

                        que.append((c, d))
                        seen.add((c,d))
        

        get_coords(a_que, a_seen)
        get_coords(p_que, p_seen)

        return list(a_seen.intersection(p_seen))




        
        