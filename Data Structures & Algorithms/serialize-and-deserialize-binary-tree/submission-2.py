# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        def dfs(root):
            if not root:
                return "None"#return a string with words None
            else:
                return ",".join([str(root.val), dfs(root.left), dfs(root.right)])

        return dfs(root)

         #helper if no child null then by commas separated we get the root.val then the left and right values   

            

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        items = deque(data.split(","))

        def helper():
            value = items.popleft()

            if value =="None":
                return None

            else:
                node = TreeNode(int(value))
                node.left = helper()
                node.right = helper()
                return node
        return helper()


       
        
