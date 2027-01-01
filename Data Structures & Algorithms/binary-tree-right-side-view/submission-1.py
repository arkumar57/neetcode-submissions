# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if root is None:

            return []

        myqueue = deque()
        myqueue.append(root)
        result = []

        while myqueue:

            size = len(myqueue)


            for _ in range(size - 1):

                node = myqueue.popleft()

                if node.left:

                    myqueue.append(node.left)
                
                if node.right:

                    myqueue.append(node.right)
            
            mynode = myqueue.popleft()
            result.append(mynode.val)

            if mynode.left:

                myqueue.append(mynode.left)
            
            if mynode.right:

                myqueue.append(mynode.right)
        

        return result

        