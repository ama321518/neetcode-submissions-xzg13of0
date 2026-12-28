# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        low = float("-inf")#left
        high = float("inf")

        def dfs(root,low,high):
            #what makes it false
            if not root:
                return True
            if  low >= root.val or high <= root.val:
                return False

            return dfs(root.left,low,root.val) and dfs(root.right,root.val,high)

        return dfs(root,low,high)
        
        