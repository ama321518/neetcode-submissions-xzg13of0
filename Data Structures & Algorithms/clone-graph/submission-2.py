"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:#base case,create hashmap
        if not node:#node is what is passed in
            return None

        hashmap = {}

        def dfs(node):
            if node in hashmap:
                return hashmap[node]
            #wrong-clone_of = node
            #wrong-clone_of.append(node)
            copy_of_old = Node(node.val)
            hashmap[node]= copy_of_old

            for neighbor in node.neighbors:
                copy_of_old.neighbors.append(dfs(neighbor))
            return copy_of_old#it gives updated of neigbors connected to it
        return dfs(node)
            


                





        