# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        

        best = float("-inf")

        def dfs(root):
            if not root:
                return 0

            nonlocal best

            left = max(dfs(root.left), 0)
            right = max(dfs(root.right),0)

            

            best = max(best, left+right+ root.val)
            return root.val + max(right,left)


        dfs(root)
        return best


        