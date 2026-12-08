# Graph Backtracking: The No-Visited DAG Theorem (Part 1 of 2) 🗺️

**The Problem**:
Given a Directed Acyclic Graph (DAG) of N nodes (0 to N - 1), find all paths from node 0 to node N - 1.

---

### 🧩 The "Visited Set" Reflex

In almost every introductory graph algorithm—BFS, DFS, Dijkstra, Cycle Detection—we are taught:
*"Always maintain a visited set to prevent infinite cycles!"*

Naturally, when developers first approach this problem, the instinct is:
- Mark visited.add(node)
- Recurse on neighbors
- Unmark visited.remove(node) upon return

**Is a visited set actually needed here?**
No! The graph is guaranteed to be a **Directed Acyclic Graph (DAG)**.

---

### 💡 Why DAGs Grant Immune Status to Backtracking

By definition, a DAG contains **zero directed cycles**:
If you follow directed edges from node u, it is impossible to ever reach node u again along that path.

Because no path can encounter an already-visited node along its current trajectory, infinite recursion is impossible:
- You do **not** need a visited set to prevent cycles.
- You do **not** need cycle detection logic.

A single mutable `path = [0]` passed down the call tree with symmetrical `path.append(neighbor)` and `path.pop()` is completely sufficient and memory-safe!

---

### ⚠️ The Exponential Nature of DAG Paths

Even for small graphs (N <= 15), how many paths can exist between node 0 and node N - 1?

Consider a **dense complete DAG** where every node i has an edge to every node j > i:
- Intermediate nodes are {1, 2, ..., N - 2} (total of N - 2 nodes).
- Any subset of intermediate nodes in increasing order forms a valid path from 0 to N - 1!

The worst-case path count is:
Total Paths = 2^(N - 2)

For N = 15:
2^13 = 8,192 distinct paths!
Because each path averages N / 2 nodes, copying paths into output takes O(N · 2^(N - 1)) work. This exponential complexity is inherent to generating all paths!

---

### 📊 Complexity

- **Time:** O(N · 2^(N - 1)) in worst-case dense DAGs. Every path must be written to the output list.
- **Auxiliary Space:** O(N) for recursion call stack and active path buffer (excluding output).

---

### 🚀 What's Next?

In Part 2, we contrast DFS backtracking with two alternative paradigms:
1. **BFS Queue Expansion**: Level-order path discovery by hop count.
2. **Top-Down Memoized DP**: Caching suffix paths across overlapping DAG subproblems!

Do you instinctively reach for a visited set in graph DFS? Let's discuss below! 👇

#LearningInPublic #Python #Algorithms #DataStructures #Backtracking #GraphTheory #LeetCode #CodingInterview
