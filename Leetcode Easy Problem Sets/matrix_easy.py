from typing import List
import collections

# Table Of Contents
# ========================================================
"""
463. Island Perimeter 
"""
# ========================================================
# 463. Island Perimeter

def islandPerimeter(grid: List[List[int]]) -> int:
    rowPtr, perimeterCount = 0 ,0
    while rowPtr < len(grid):
        colPtr = 0
        while colPtr < len(grid[rowPtr]):
            print(rowPtr, colPtr)
            if grid[rowPtr][colPtr] == 1:
                # Checks for the Left and Right Side Walls
                if colPtr - 1 == -1:
                    perimeterCount += 1
                if colPtr + 1 == len(grid[rowPtr]):
                    perimeterCount += 1
                # Checks for the Ceiling and Floor Walls
                if rowPtr - 1 == -1:
                    perimeterCount += 1
                if rowPtr + 1 == len(grid):
                    perimeterCount += 1
                # Check if Left Cell is Empty
                if colPtr - 1 != -1 and grid[rowPtr][colPtr - 1] == 0:
                    perimeterCount += 1
                # Check Right Cell is Empty
                if colPtr + 1 < len(grid[rowPtr]) and grid[rowPtr][colPtr + 1] == 0:
                    perimeterCount += 1
                # Check Top Cell is Empty
                if rowPtr - 1 != -1 and grid[rowPtr - 1][colPtr] == 0:
                    perimeterCount += 1
                # Check Bottom Cell is Empty
                if rowPtr + 1 < len(grid) and grid[rowPtr + 1][colPtr] == 0:
                    perimeterCount += 1
            colPtr += 1
        rowPtr += 1
    return perimeterCount

grid = [[1,0]]
print(islandPerimeter(grid))

grid = [[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]
print(islandPerimeter(grid))