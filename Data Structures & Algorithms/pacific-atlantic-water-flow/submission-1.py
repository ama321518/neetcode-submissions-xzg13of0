class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #key rule - for water to flow has to be lower than or same as height looking at
        if not heights:
            return []
        rows,cols = len(heights),len(heights[0])

        pacific = set()
        atlantic = set()#in the end we will comapre and see whats in both thats why we need these two
        def dfs(r,c,visited,prev):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            #cordinates
            if (r, c) in visited:
                return 

            if heights[r][c] < prev:
                return #what would make us stoo esrly-if it were bigger
            visited.add((r,c))#check all the reasons to stop first, then mark the cell.
            dfs(r + 1, c, visited, heights[r][c])
            dfs(r - 1, c, visited, heights[r][c])
            dfs(r, c + 1, visited, heights[r][c])
            dfs(r, c - 1, visited, heights[r][c])

        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])
            dfs(rows-1, c, atlantic, heights[rows-1][c])

        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, cols-1, atlantic, heights[r][cols-1])

        result = []
        for r in range(rows):
            for c in range(cols):
                if (r,c) in pacific and  (r,c) in atlantic:
                    result.append([r,c])
        return result









            









        