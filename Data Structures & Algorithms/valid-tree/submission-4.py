class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''1. A tree with n nodes has n - 1 edges. If the edge count is different, return False.
2. Make a neighbors list for every node, from the edges.
3. Make an empty visited set.
4. Write a helper that takes one node.
5. In the helper: if the node is already visited, stop.
6. Otherwise, add the node to visited.
7. Then call the helper on each of its neighbors.
8. Start the helper at node 0.
9. After it finishes, check the visited count.
10. If the visited count equals n, return True. Otherwise, return False.'''
    
        if len(edges)!= n-1:
            return False

        neighbors = {}#make an empty neigbors list for each node in n
        for i in range(n):
            neighbors[i] = []
        
        # unto next part we are turning each node:neigbor
        for a , b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        visited = set()
        def dfs(node):
            if node in visited:
                return
            else:
                visited.add(node)

                #neighbor part
            for neighbor in neighbors[node]:
                dfs(neighbor)

        dfs(0)
        return len(visited) == n 

            






        


        



        