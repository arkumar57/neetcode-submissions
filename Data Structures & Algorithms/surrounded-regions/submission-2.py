class Solution:
    def solve(self, board: List[List[str]]) -> None:

        visited =set()

        myqueue = deque()

        rows = len(board)
        cols = len(board[0])

        for i in range(rows):

            for j in range(cols):

                if board[i][j] == "O" and (i, j) not in visited and (i == 0 or i == rows - 1 or j == 0 or j == cols - 1):

                    myqueue.append((i, j))
                    visited.add((i, j))


        while myqueue:

            x, y = myqueue.popleft()

            for a,b in [(x + 1, y), (x - 1, y), (x , y + 1), (x, y - 1)]:

                if a >= 0 and a < rows and b >= 0 and b < cols and board[a][b] == "O" and (a,b) not in visited:
                    visited.add((a,b))
                    myqueue.append((a,b))
        
        for l in range(rows):

            for m in range(cols):

                if board[l][m] == "O" and (l, m) not in visited:

                    board[l][m] = "X"









        