# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and not subRoot:
            return True
        if not root or not subRoot:
            return False

        def helper(a, b):
            if not a and not b:
                return True
            if not a or not b:
                return False

            if a.val != b.val:
                return False

            return helper(a.left, b.left) and helper(a.right, b.right)#deals with the values 

        #deals with the whole root
        return helper(root,subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        


        