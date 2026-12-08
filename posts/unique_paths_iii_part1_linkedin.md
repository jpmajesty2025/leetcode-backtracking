# Grid Hamiltonian Paths: Invariants & Manhattan Pruning (Part 1 of 2) 🧭

**The Problem**:
You are given an $m \times n$ grid containing:
- `1`: Starting square (exactly one)
- `2`: Ending square (exactly one)
- `0`: Empty squares to walk over
- `-1`: Obstacles to avoid
Return the number of 4-directional walks from start to end that visit **every non-obstacle square exactly once**.

---

### 🧩 The Hamiltonian Challenge

In graph theory, visiting every non-obstacle vertex exactly once is the **Hamiltonian Path problem**—a classically NP-complete challenge!
In an arbitrary graph, this is notoriously intractable.
However, LeetCode 980 provides a crucial constraint:
$$m \times n \le 20$$
With at most 20 cells, the combinatorial space is tightly bounded!

---

### ⚠️ Common Backtracking Pitfalls

1️⃣ **Confusing Counter Invariants**: Many implementations count empty squares and check `remaining == -1` at the end square. This off-by-one convention makes base cases error-prone.
2️⃣ **Grid Mutation Leaks**: Modifying `grid[r][c] = -1` in-place risks leaving the caller's grid permanently corrupted if an unexpected exception occurs.
3️⃣ **Blind Exploration**: Plain DFS continues branching even when the destination is physically unreachable in the remaining step budget!

---

### 💡 2 Key Invariants for Surgical Backtracking

1️⃣ **Unified Step Budget**:
Count all walkable cells up front:
$$\text{target\_count} = \text{start (1)} + \text{end (2)} + \text{count of empty cells (0)}$$
Starting at `step = 1`, reaching `end` is valid if and only if:
$$\text{step} == \text{target\_count}$$
No confusing negative counters!

2️⃣ **Manhattan Distance Bounding**:
At any square $(r, c)$ with `step` squares visited:
$$\text{rem\_steps} = \text{target\_count} - \text{step}$$
Calculate the Manhattan distance to the destination:
$$\text{dist} = |r - \text{end\_r}| + |c - \text{end\_c}|$$
If $\text{dist} > \text{rem\_steps}$, the destination is physically unreachable in time!
**Prune the branch immediately!**

---

### 📊 Complexity

- **Time:** $O(4^{m \cdot n})$ theoretical upper bound. Manhattan distance pruning and obstacle boundaries prune the vast majority of dead ends, completing in under 0.1 ms!
- **Auxiliary Space:** $O(m \cdot n)$ call stack frames.

---

### 🚀 What's Next?

Backtracking with distance bounding is fast and intuitive.
Notice the constraint again: $m \times n \le 20$.
**Twenty cells fit inside a single 32-bit integer!**

In Part 2, we explore:
1. **Zero-Mutation Bitmask DFS**: Pure bitwise operations in CPU registers without modifying the grid.
2. **Bitmask Dynamic Programming**: Memoizing subproblem states `(current_cell, visited_mask)`.

How do you prune your grid searches: Manhattan distance bounds or connectivity checks? Let's discuss below! 👇

#LearningInPublic #Python #Algorithms #DataStructures #Backtracking #LeetCode #CodingInterview #SoftwareEngineering
