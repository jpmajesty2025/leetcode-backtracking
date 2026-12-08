"""
LeetCode 980: Unique Paths III (Bitmask Dynamic Programming with Memoization)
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
- Time: O((m*n) * 2^(m*n)). Top-down DP explores at most (m*n) * 2^(m*n) unique states,
  where m*n <= 20.
- Space: O((m*n) * 2^(m*n)) memoization hash table + O(m*n) recursion stack.
"""

from typing import Dict, List, Tuple


def unique_paths_iii(grid: List[List[int]]) -> int:
    """
    Find Hamiltonian walks using top-down dynamic programming with bitmask memoization.

    Key Invariants & Mechanics:
    1. Exact State Tuple:
       A subproblem is uniquely identified by `(current_cell_idx, visited_mask)`.
       Because m * n <= 20, the visited state is represented by a single integer mask.
    2. Overlapping Subproblem Memoization:
       If multiple different paths arrive at the same cell `idx` having visited the
       exact same subset of cells `visited_mask`, the number of ways to complete the
       Hamiltonian walk from that state is identical. Memoizing avoids re-evaluating
       duplicate subtrees.
    3. Base Case:
       When `idx == end`, return 1 if `visited_mask == target_mask` else 0.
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

    memo: Dict[Tuple[int, int], int] = {}

    def dfs(idx: int, visited_mask: int) -> int:
        if idx == end:
            return 1 if visited_mask == target_mask else 0

        state = (idx, visited_mask)
        if state in memo:
            return memo[state]

        r, c = divmod(idx, cols)
        total_ways = 0

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                next_idx = nr * cols + nc
                bit = 1 << next_idx
                if (target_mask & bit) and not (visited_mask & bit):
                    total_ways += dfs(next_idx, visited_mask | bit)

        memo[state] = total_ways
        return total_ways

    return dfs(start, 1 << start)


class Solution:
    """LeetCode submission interface wrapper."""

    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        return unique_paths_iii(grid)
