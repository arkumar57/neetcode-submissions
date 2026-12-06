# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        

        node = root

        mylist = []

        stack = []

        while True:

            if node:

                stack.append(node)
                node = node.left

            else:
                if stack:

                    node = stack.pop()

                    mylist.append(node.val)

                    if len(mylist) == k:
                        return mylist[-1]

                    node = node.right
                
                else:
                    break

        return -1





