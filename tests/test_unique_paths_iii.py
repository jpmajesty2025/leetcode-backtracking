from typing import List, Set, Tuple
import pytest
from hypothesis import given, settings, strategies as st

import unique_paths_iii as backtracking_module
import unique_paths_iii_bitmask as bitmask_module
import unique_paths_iii_memo as memo_module

MODULES = [
    backtracking_module,
    bitmask_module,
    memo_module,
]

IMPLS = [m.unique_paths_iii for m in MODULES]


@pytest.mark.parametrize("impl", IMPLS)
def test_leetcode_example_1(impl):
    grid = [
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 2, -1],
    ]
    assert impl(grid) == 2


@pytest.mark.parametrize("impl", IMPLS)
def test_leetcode_example_2(impl):
    grid = [
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 2],
    ]
    assert impl(grid) == 4


@pytest.mark.parametrize("impl", IMPLS)
def test_leetcode_example_3(impl):
    # Cannot walk over both 0s without hitting end (2) prematurely
    grid = [
        [0, 1],
        [2, 0],
    ]
    assert impl(grid) == 0


@pytest.mark.parametrize("impl", IMPLS)
def test_minimal_two_cell_grid(impl):
    grid = [[1, 2]]
    assert impl(grid) == 1


@pytest.mark.parametrize("impl", IMPLS)
def test_blocked_by_obstacles(impl):
    grid = [
        [1, -1],
        [-1, 2],
    ]
    assert impl(grid) == 0


@pytest.mark.parametrize("impl", IMPLS)
def test_empty_grid_boundary(impl):
    assert impl([]) == 0
    assert impl([[]]) == 0


@pytest.mark.parametrize("impl", IMPLS)
def test_caller_grid_not_mutated(impl):
    grid = [
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 2, -1],
    ]
    original = [row[:] for row in grid]
    impl(grid)
    assert grid == original, "Algorithm must not leave grid in a permanently mutated state"


@pytest.mark.parametrize("module", MODULES)
def test_solution_class_wrapper(module):
    sol = module.Solution()
    grid = [
        [1, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 2, -1],
    ]
    assert sol.uniquePathsIII(grid) == 2


def _independent_hamiltonian_oracle(grid: List[List[int]]) -> int:
    """Independent oracle finding all Hamiltonian paths using an explicit visited set."""
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    start = end = None
    target_nodes: Set[Tuple[int, int]] = set()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != -1:
                target_nodes.add((r, c))
            if grid[r][c] == 1:
                start = (r, c)
            elif grid[r][c] == 2:
                end = (r, c)

    if not start or not end:
        return 0

    valid_paths = 0

    def dfs(curr: Tuple[int, int], visited: Set[Tuple[int, int]]):
        nonlocal valid_paths
        if curr == end:
            if len(visited) == len(target_nodes):
                valid_paths += 1
            return

        r, c = curr
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nxt = (r + dr, c + dc)
            if nxt in target_nodes and nxt not in visited:
                visited.add(nxt)
                dfs(nxt, visited)
                visited.remove(nxt)

    dfs(start, {start})
    return valid_paths


@pytest.mark.parametrize("impl", IMPLS)
@given(
    rows=st.integers(min_value=2, max_value=3),
    cols=st.integers(min_value=2, max_value=3),
    obstacle_mask=st.integers(min_value=0, max_value=7),
)
@settings(max_examples=30)
def test_hypothesis_independent_oracle(impl, rows, cols, obstacle_mask):
    # Construct a small grid with 1 at (0, 0), 2 at (rows-1, cols-1), and some obstacles
    grid = [[0] * cols for _ in range(rows)]
    grid[0][0] = 1
    grid[rows - 1][cols - 1] = 2

    # Deterministically place a couple of obstacles based on mask
    cell_idx = 0
    for r in range(rows):
        for c in range(cols):
            if (r, c) not in ((0, 0), (rows - 1, cols - 1)):
                if (obstacle_mask >> cell_idx) & 1:
                    grid[r][c] = -1
                cell_idx += 1

    grid_copy = [row[:] for row in grid]
    result = impl(grid)
    oracle = _independent_hamiltonian_oracle(grid_copy)

    # Invariance: output must be non-negative integer
    assert result >= 0
    # Exact agreement with independent graph DFS oracle
    assert result == oracle
