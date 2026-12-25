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

            left = max(0, dfs(root.left))#need max here for if neg takes the bigger
            right = max(0, dfs(root.right))

            total = root.val + left + right


            best = max(best, total)

            both_sides = root.val + max(left, right)#choose which side left or write to move
            return both_sides#So the return is how a child hands its go up number to its parent.

        dfs(root)

        return best



        