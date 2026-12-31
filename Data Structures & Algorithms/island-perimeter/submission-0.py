from collections import deque

class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        def neighbors(grid, r, c):
            R, C = len(grid), len(grid[0])
            result = []
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < R and 0 <= nc < C):
                    continue
                result.append((nr,nc))
                
            return result
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    start = (r, c)
        
        q = deque([start])
        seen = {start}
        perimeter = 0
        while q:
            added_perimeter = 4
            r,c = q.popleft()
            for nr,nc in neighbors(grid, r, c):
                if grid[nr][nc]==1:
                    added_perimeter -= 1
                    if (nr,nc) not in seen:
                        seen.add((nr,nc))
                        q.append([nr,nc])
            perimeter += added_perimeter
        return perimeter
                    

            
