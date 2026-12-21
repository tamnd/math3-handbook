---
title: Limits and later work
---

## Degenerate bipartite graphs

A graph is [[degenerate-graph|$r$-degenerate]] if each of its subgraphs has a vertex of degree at most $r$ (@def:vcol-degenerate). A bipartite graph in which every vertex of one part has degree at most $r$ is $r$-degenerate. Let $H'$ be a subgraph of it. If $H'$ has a vertex of this part, that vertex has degree at most $r$ in $H'$. Otherwise $H'$ has no edges. The converse fails: two disjoint stars $K_{1,3}$, with the centers in different parts, form a 1-degenerate forest.

Erdős conjectured in 1967 that $\operatorname{ex}(n, H) = O(n^{2 - 1/r})$ for every $r$-degenerate bipartite graph $H$ [@erdos1967]. @thm:drch-turan-bipartite proves this when the vertices of one part have degree at most $r$. For the general case, Alon, Krivelevich and Sudakov used dependent random choice to prove $\operatorname{ex}(n, H) \le h^{1/(2r)} n^{2 - 1/(4r)}$, where $h$ is the number of vertices of $H$ [@alonkrivelevichsudakov2003]. The survey of Fox and Sudakov gives $\operatorname{ex}(n, H) < n^{2 - 1/(8r)}$ for $n > h^{10}$ [@foxsudakov2011, Theorem 7.5]. The exponent $2 - 1/r$ is still open.

Erdős and Simonovits conjectured that for each bipartite graph $H$ with a cycle, $\operatorname{ex}(n, H)$ is of order $n^{\alpha}$ for a rational $\alpha$ with $1 < \alpha < 2$. The method gives only upper bounds, and lower bounds need constructions such as the norm graphs of @sec:drch-turan.

## Ramsey numbers of degenerate graphs

Burr and Erdős also conjectured that $r(H) \le c(r) \, n$ for each $r$-degenerate graph $H$ with $n$ vertices [@burrerdos1975]. This is stronger than the conjecture for bounded degree in @sec:drch-ramsey, since a graph with maximum degree $\Delta$ is $\Delta$-degenerate. Kostochka and Rödl proved the first polynomial bound, $r(H) \le c(r) \, n^2$. Kostochka and Sudakov proved $r(H) \le c(r, \varepsilon) \, n^{1 + \varepsilon}$ for each fixed $\varepsilon > 0$, and Fox and Sudakov reached $r(H) \le 2^{c(r) \sqrt{\log n}} \, n$ [@foxsudakov2011, Section 7.2].

Lee proved the conjecture of Burr and Erdős in 2017 [@lee2017]. His proof uses dependent random choice as one of its tools. The cube $Q_d$ is $d$-degenerate, so Lee's theorem gives $r(Q_d) \le c(d) \, 2^d$. But $c(d)$ grows with $d$, so this does not prove the conjecture $r(Q_d) = O(2^d)$ of @sec:drch-ramsey.

## Where the method stops

The lemma needs many edges. Let $r = 2$, let $n \ge 6$, and suppose that $d < \sqrt{n}$. For $t \ge 2$ the first term of @eq:drch-condition is at most $d^2/n < 1$. For $t = 1$ the second term is at least $(n - 1)/2$, which is more than $d$. So the condition fails for every $t$, and the lemma says nothing about graphs with fewer than $n^{3/2}/2$ edges.

The set $U$ is also small. In @thm:drch-lemma both the size of $U$ and the number $m$ of common neighbors cannot be linear in $n$ at once. Kostochka and Sudakov gave graphs with $n$ vertices and at least $n (n - 2)/4$ edges in which every set of linear size has a pair with $o(n)$ common neighbors [@foxsudakov2011, Proposition 4.1]. Their vertices are the binary words of length $\log_2 n$, and two words are adjacent when they differ in at most half of the places.

The survey of Fox and Sudakov [@foxsudakov2011] has many more uses of the method: Ramsey-Turán problems, sum sets in additive combinatorics, and versions for hypergraphs.

::: check chk:drch-limits
1. Show that $C_6$ is 2-degenerate, and say which theorem of this chapter bounds $\operatorname{ex}(n, C_6)$.
2. Why does a graph with maximum degree $\Delta$ have no subgraph of minimum degree more than $\Delta$?
3. Which bound does @cor:drch-cube give for $Q_6$? Why does Lee's theorem not prove $r(Q_d) = O(2^d)$?
:::
