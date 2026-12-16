---
title: Summary
---

- A directed graph with no directed cycle is acyclic, exactly when it has a topological order. Kahn's algorithm removes sources one at a time.
- The strong components split the vertices, and the condensation is acyclic. Tarjan's algorithm finds the components with one depth-first search.
- Robbins: a graph with at least two vertices has a strong orientation if and only if it is 2-edge-connected.
- A tournament is an orientation of $K_n$. It is transitive if and only if it is acyclic, if and only if its scores are $0, 1, \dots, n - 1$.
- Rédei: every tournament has a Hamiltonian path, and binary insertion finds one with about $n \log_2 n$ games. Camion: a tournament with at least three vertices has a Hamiltonian cycle if and only if it is strong. Moon: in a strong tournament each vertex lies on cycles of all lengths from 3 to $n$.
- Landau: a vertex of largest score is a king. Integers $s_1 \le \dots \le s_n$ are a score sequence if and only if $s_1 + \dots + s_k \ge \binom{k}{2}$ for all $k$, with equality for $k = n$.
- Gallai-Roy: every orientation $D$ of $G$ has $\ell(D) \ge \chi(G) - 1$, and some orientation has equality. The recursion $a(G) = a(G - e) + a(G / e)$ for acyclic orientations proves Stanley's theorem.
- A directed graph whose underlying graph is connected has an Euler circuit if and only if $\deg^{+}(v) = \deg^{-}(v)$ at every vertex. An Euler circuit of $B(k, n)$ gives a de Bruijn sequence.
- A directed acyclic graph has exactly one kernel, and Richardson extends existence to graphs with no odd directed cycle. Chvátal-Lovász: every directed graph has a semi-kernel.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\deg^{+}(v)$ | the out-degree of $v$ | @sec:dig-basics |
| $\deg^{-}(v)$ | the in-degree of $v$ | @sec:dig-basics |
| $s(v)$ | the score of $v$ in a tournament | @sec:dig-tournaments |
| $\ell(D)$ | the largest length of a directed path of $D$, in arcs | @sec:dig-gallai-roy |
| $B(k, n)$ | the de Bruijn graph | @sec:dig-de-bruijn |
