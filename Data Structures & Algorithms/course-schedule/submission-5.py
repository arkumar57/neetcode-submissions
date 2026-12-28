class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = defaultdict(list)


        indegree = [0] * numCourses
        
        myqueue = deque()
        
        for src, dst in prerequisites:

            
            indegree[dst] += 1
            graph[src].append(dst)
        
        for i in range(numCourses):

            if indegree[i] == 0:

                myqueue.append(i)
        
        finish = 0
        while myqueue:

            element = myqueue.popleft()

            finish += 1

            for nei in graph[element]:
                
                indegree[nei] -= 1
                if indegree[nei] == 0:

                    myqueue.append(nei)
        

        return finish == numCourses


            



