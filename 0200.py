class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        def dfs(node: tuple):
            if (
                    (node[0] < 0 or node[0] >= len(grid[0]) or
                    node[1] < 0 or node[1] >= len(grid)) or
                    grid[node[1]][node[0]] == "0" or
                    node in visited
                ):
                return
            visited.add(node)
            dfs((node[0]+1, node[1]))
            dfs((node[0]-1, node[1]))
            dfs((node[0], node[1]+1))
            dfs((node[0], node[1]-1))

        count = 0
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if (x,y) not in visited and grid[y][x] != "0":
                    count += 1
                    dfs((x,y))
        return count
        
