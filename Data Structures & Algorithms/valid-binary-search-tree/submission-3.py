# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:


        stack = []

        
        if root:

            stack.append((root, float('-inf'), float('inf')))


        while stack:

            node, left_range, right_range = stack.pop()

            if left_range < node.val < right_range:

                if node.right:

                    stack.append((node.right, node.val, right_range))
                
                if node.left:

                    stack.append((node.left, left_range, node.val))

            else:

                return False
        
        return True




        

        
        