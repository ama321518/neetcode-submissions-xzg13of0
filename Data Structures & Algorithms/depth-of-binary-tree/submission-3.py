# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        

        #best = 0

        def dfs(node):
            if not node:
                return 0

            #nonlocal best

            left = dfs(node.left)
            right = dfs(node.right)

            return max(left, right) + 1 #does work of best
        return dfs(root)
       


        