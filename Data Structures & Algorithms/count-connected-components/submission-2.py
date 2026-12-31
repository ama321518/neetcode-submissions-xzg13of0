class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        hashmap = {}

        for i in range(n):
            hashmap[i] = []

        for a, b in edges:
            hashmap[a].append(b)
            hashmap[b].append(a)


        visited = set()
        count = 0

        def dfs(node):
            if node in visited:
                return
            visited.add(node)

            for connected in hashmap[node]:
                dfs(connected)
        for i in range(n):  
            if i not in visited:
                dfs(i)
                count += 1

            
            
        return count





        