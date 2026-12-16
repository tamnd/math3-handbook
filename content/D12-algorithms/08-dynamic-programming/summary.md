---
title: Summary
---

- Dynamic programming solves each subproblem once and stores its answer, from the top down by memoization or from the bottom up by a table. The subproblems and their dependencies form an acyclic graph, and the cost is the sum over the subproblems of the work of each (@def:dyp-subproblem-graph, @prop:dyp-memo-cost).
- The weighted intervals, sorted by finish time, give the recurrence $\mathrm{OPT}(j) = \max(\mathrm{OPT}(j-1), v_j + \mathrm{OPT}(p(j)))$, solved in $O(n \log n)$ steps (@prop:dyp-weighted-intervals, @alg:dyp-weighted-intervals).
- The longest increasing subsequence takes $O(n^2)$ steps by its plain table, and $O(n \log n)$ steps by the table of least ends, the tops of patience sorting (@alg:dyp-lis, @prop:dyp-lis-patience).
- The longest common subsequence and the edit distance fill a table over pairs of prefixes in $O(mn)$ steps (@def:dyp-lcs, @thm:dyp-lcs, @alg:dyp-lcs, @def:dyp-edit-distance, @thm:dyp-edit-distance, @alg:dyp-edit-distance). Hirschberg's method keeps the time and uses linear space.
- The knapsack table takes $O(nW)$ steps, and subset sum is a table of truth values. These bounds are pseudo-polynomial, not polynomial in the bits of the input (@def:dyp-knapsack, @thm:dyp-knapsack, @alg:dyp-knapsack, @def:dyp-pseudo-polynomial).
- Matrix chains and optimal binary search trees use the intervals as subproblems, with $O(n^3)$ steps; there are Catalan many orders (@prop:dyp-matrix-chain, @alg:dyp-matrix-chain, @thm:dyp-optimal-bst, @alg:dyp-optimal-bst). Knuth's monotone roots give $O(n^2)$.
- In a tree, two values per vertex give a largest independent set in $O(n)$ steps (@prop:dyp-tree-independent). The travelling salesman table over subsets and last cities takes $O(2^n n^2)$ steps, against $(n-1)!$ tours (@thm:dyp-held-karp, @alg:dyp-held-karp).
- Bellman-Ford and Floyd-Warshall are dynamic programs whose extra parameter cuts the cycles of the subproblem graph. Subpaths of shortest paths are shortest (@prop:dyp-optimality), but the principle fails for longest simple paths.
- In Lean, `Nat.fib`, `Nat.choose` and `catalan` come with their recurrences, and a function that passes pairs computes the Fibonacci numbers in linear time with a proof that it equals `Nat.fib`.
