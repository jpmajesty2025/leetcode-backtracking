# Beyond DFS: BFS Queues vs. Memoized DP on DAGs (Part 2 of 2) ⚡

In Part 1, we saw why DFS backtracking needs zero visited sets on a DAG (LeetCode 797).

DFS is simple and intuitive, but how does it stack up against other paradigms?
- Can we discover paths in shortest-hop order with **BFS**?
- Can we exploit overlapping subproblems with **Top-Down DP**?

Let's compare all three approaches.

---

### 🚀 Alternative 1: BFS Path-Queue Exploration

Instead of depth-first exploration, maintain a queue of candidate path prefixes:
1. Initialize queue: `deque([[0]])`.
2. Pop frontier path with `u = path[-1]`.
3. If `u == N - 1`, append path to results.
4. Otherwise, push `path + [v]` for each neighbor `v` of `u`.

**Advantages**:
- **Hop-Count Sorted**: Finds paths in non-decreasing order of hop count.
- **Stack-Safe**: Iterative queue on the heap with zero recursion.

---

### 💡 Alternative 2: Top-Down Memoized DP on DAGs

Because DAGs are acyclic, topological subproblems have optimal substructure:
*"All paths from u to N - 1 equal the union of paths from each neighbor v to N - 1."*

Using memoization:
- Base case: `dfs(N - 1) = [[N - 1]]`
- Transition: `paths(u) = [[u] + p for v in graph[u] for p in paths(v)]`
- Cache `paths(u)` in `memo[u]`.

When multiple edges converge onto a node, its suffix paths are reused instantly without re-traversing its subgraph!

---

### 💥 The Benchmark (Dense DAG N = 14, 4,096 Paths)

- **DFS Backtracking**: 3.00 ms | **O(N) stack** | Branch order
- **BFS Path Queue**: **2.39 ms** | O(2^N · N) heap | **Shortest hops first**
- **Memoized DP**: 2.55 ms | O(2^N · N) heap | Subproblem order

**Trade-Off**:
DFS backtracking uses optimal **O(N) auxiliary stack** by mutating a single path in-place. BFS and Memoized DP trade O(2^N · N) heap memory for shortest-hop ordering and suffix caching.

---

### 🧪 Verification

Verified with pytest and Hypothesis (24 test cases):
- **Edge Cases**: LeetCode examples, minimal 2-node graph, linear chains, disconnected targets.
- **Dense DAG Stress**: Validated exact 2^(N - 2) path count on complete DAGs.
- **Property Fuzzing**: Cross-checked against an independent oracle across randomized DAGs.

---

### 🎯 Key Takeaway

DAGs enable unique algorithmic flexibility: DFS gives optimal O(N) auxiliary memory, BFS delivers natural shortest-hop ordering, and Memoized DP unlocks subproblem reuse.

Which traversal strategy do you prefer for DAG path problems? Let's discuss below! 👇

#LearningInPublic #Python #Algorithms #DataStructures #Backtracking #GraphTheory #LeetCode #CodingInterview
