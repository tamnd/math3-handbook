---
title: Summary
---

- Dependent random choice takes the common neighborhood $A$ of a few random vertices. A set $S$ lies in $A$ with probability $(\lvert N(S) \rvert / n)^t$, so sets with few common neighbors rarely lie in $A$.
- If $d^t / n^{t-1} - \binom{n}{r} (m/n)^t \ge a$, then a graph with $n$ vertices and average degree $d$ has a set $U$ of at least $a$ vertices in which every $r$ vertices have at least $m$ common neighbors. The proof deletes one vertex from each bad set in $A$.
- If every $r$ vertices of a set $U$ with $\lvert U \rvert \ge \max(a, r)$ have $a + b$ common neighbors, then a greedy map embeds $H$. Here $H$ is bipartite with parts of $a$ and $b$ vertices, and each vertex of the second part has at most $r$ neighbors.
- Such a bipartite graph $H$ with $h$ vertices has $\operatorname{ex}(n, H) < h \, n^{2 - 1/r}$. For $K_{s,t}$ the lemma gives the bound of Kővári, Sós and Turán up to a constant factor of about 2.
- Each bipartite graph $H$ with $n$ vertices and maximum degree $\Delta$ has $r(H) \le \Delta \, 2^{\Delta + 3} n$. The proof keeps the bad sets and steers the embedding around them. For cubes, $r(Q_d) \le d \, 2^{2d+3}$.
- A graph with $n$ vertices and $\varepsilon n^2$ edges contains the 1-subdivision of $K_k$ for each $k \le \varepsilon^{3/2} \sqrt{n}$. Alon, Krivelevich and Sudakov reached the order $\varepsilon \sqrt{n}$.
- For $r = 2$ the lemma gives nothing for graphs with fewer than $n^{3/2}/2$ edges. The bound of Erdős for degenerate graphs and the bound $r(Q_d) = O(2^d)$ are conjectures.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N(S)$ | the common neighborhood of a set $S$ of vertices | @sec:drch-opening |
| $r(H)$ | the Ramsey number of a graph $H$ | @sec:drch-ramsey |
| $Q_d$ | the cube of dimension $d$, with $2^d$ vertices | @sec:drch-ramsey |
