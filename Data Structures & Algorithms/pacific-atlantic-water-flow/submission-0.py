class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        pacific = set()
        atlantic = set()

        def dfs(row, col, reached, prev_height):
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return
            if (row, col) in reached:
                return
            if heights[row][col] < prev_height:
                return
            reached.add((row, col))
            dfs(row - 1, col, reached, heights[row][col])
            dfs(row + 1, col, reached, heights[row][col])
            dfs(row, col - 1, reached, heights[row][col])
            dfs(row, col + 1, reached, heights[row][col])

        for col in range(cols):
            dfs(0, col, pacific, heights[0][col])
            dfs(rows - 1, col, atlantic, heights[rows - 1][col])
        for row in range(rows):
            dfs(row, 0, pacific, heights[row][0])
            dfs(row, cols - 1, atlantic, heights[row][cols - 1])

        result = []
        for row in range(rows):
            for col in range(cols):
                if (row, col) in pacific and (row, col) in atlantic:
                    result.append([row, col])
        return result

        