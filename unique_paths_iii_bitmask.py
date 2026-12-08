"""
LeetCode 980: Unique Paths III (Bitmask State DFS)
https://leetcode.com/problems/unique-paths-iii/

You are given an m x n integer array grid where grid[i][j] could be:
- 1 representing the starting square. There is exactly one starting square.
- 2 representing the ending square. There is exactly one ending square.
- 0 representing empty squares we can walk over.
- -1 representing obstacles that we cannot walk over.

Return the number of 4-directional walks from the starting square to the ending
square, that walk over every non-obstacle square exactly once.

Constraints:
- m == grid.length
- n == grid[i].length
- 1 <= m, n <= 20
- 1 <= m * n <= 20
- -1 <= grid[i][j] <= 2
- There is exactly one starting cell and one ending cell.

Complexity:
- Time: O(4^(m*n)) worst case upper bound. Bitwise operations execute in CPU registers,
  eliminating 2D grid mutations and restorations.
- Space: O(m * n) recursion stack space. Zero mutation of caller's grid.
"""

from typing import List


def unique_paths_iii(grid: List[List[int]]) -> int:
    """
    Find Hamiltonian walks using an integer bitmask to track visited squares.

    Key Invariants & Mechanics:
    1. 20-Bit State Representation:
       Since m * n <= 20, the entire grid graph fits in a single 32-bit integer.
       Each cell (r, c) maps to a unique 1D index `r * cols + c` in [0, 19].
    2. Bitwise Invariant & Zero Mutation:
       `target_mask` stores all non-obstacle squares. A cell `next_idx` is walkable iff:
       `(target_mask & (1 << next_idx)) and not (visited_mask & (1 << next_idx))`.
       This completely eliminates in-place modifications to the caller's grid.
    3. Manhattan Distance Pruning:
       Prunes branches where remaining steps cannot cover the Manhattan distance
       to the destination.
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    start = 0
    end = 0
    target_mask = 0

    for r in range(rows):
        for c in range(cols):
            val = grid[r][c]
            idx = r * cols + c
            if val != -1:
                target_mask |= (1 << idx)
            if val == 1:
                start = idx
            elif val == 2:
                end = idx

    end_r, end_c = divmod(end, cols)
    total_target_steps = target_mask.bit_count()
    path_count = 0

    def dfs(r: int, c: int, visited_mask: int, step: int) -> None:
        nonlocal path_count
        idx = r * cols + c
        if idx == end:
            if visited_mask == target_mask:
                path_count += 1
            return

        rem_steps = total_target_steps - step
        if abs(r - end_r) + abs(c - end_c) > rem_steps:
            return

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                next_idx = nr * cols + nc
                bit = 1 << next_idx
                # Check if next_idx is an unvisited walkable cell
                if (target_mask & bit) and not (visited_mask & bit):
                    dfs(nr, nc, visited_mask | bit, step + 1)

    dfs(start // cols, start % cols, 1 << start, 1)
    return path_count


class Solution:
    """LeetCode submission interface wrapper."""

    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        return unique_paths_iii(grid)
