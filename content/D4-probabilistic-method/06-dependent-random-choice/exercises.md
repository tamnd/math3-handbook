---
title: Exercises
---

::: exercise exr:drch-numbers {level=1}
Let $n = 1000$, $d = 300$, $r = 2$ and $m = 10$. Compute the left side of @eq:drch-condition for $t = 1, \dots, 5$. Which $t$ is best, which $a$ does @thm:drch-lemma give, and which size does its proof give?
:::

::: exercise exr:drch-cube-degrees {level=1}
For the cube $Q_4$, find the number of vertices, the degree of each vertex, the number of edges and the sizes of the two parts. Compare the bound of @cor:drch-cube for $r(Q_4)$ with the bound $2^{3d}$.
:::

::: exercise exr:drch-subdivision-count {level=1}
Show that the 1-subdivision of $K_k$ has $k(k + 1)/2$ vertices and $k(k - 1)$ edges, and check the numbers for $k = 5$ in @fig:drch-subdivision. Show that $k(k + 1)/2 \le k^2$ for each $k \ge 1$.
:::

::: exercise exr:drch-common-q3 {level=1}
In the cube $Q_3$, find the number of common neighbors of two vertices at distance 1, 2 and 3. Find a set of 4 vertices of $Q_3$ in which every 2 vertices have exactly 2 common neighbors.
:::

::: exercise exr:drch-embedding-tight {level=2}
Change @lem:drch-embedding so that every $r$ vertices of $U$ have at least $a + b - 1$ common neighbors. Prove that $G$ still contains $H$. Where does your proof use that no vertex is adjacent to itself? Show by an example that $a + b - 2$ common neighbors are not enough.
:::

::: exercise exr:drch-kst-compare {level=2}
For $s = 2$ and $t = 2, 3, 10$, compute three constants $c$ in bounds of the form $c \, n^{3/2}$ for $\operatorname{ex}(n, K_{2,t})$. Use the constant of @prop:drch-kst-again, the constant $h = 2 + t$ of @thm:drch-turan-bipartite, and the constant $\frac{1}{2} (t - 1)^{1/2}$ of @thm:tur-kst without its linear term. Which is best?
:::

::: exercise exr:drch-ramsey-families {level=2}
Use @thm:drch-ramsey-bipartite to show that $r(C_{2k}) \le 128 k$ for each $k \ge 2$, and that $r(K_{s,s}) \le s^2 \, 2^{s+4}$ for each $s \ge 1$. Compare the second bound with the lower bound $r(K_{s,s}) \ge 2s$.
:::

::: exercise exr:drch-r-c4 {level=2}
Prove that $r(C_4) = 6$. For the upper bound, take a vertex $v$ of $K_6$ with 3 edges of one color. For the lower bound, color the edges of $K_5$ so that each color forms a 5-cycle. Compare with the bound of @thm:drch-ramsey-bipartite.
:::

::: exercise exr:drch-subdivision-turan {level=2}
Let $F$ be a graph with $f \ge 1$ vertices and $q$ edges, and let $F'$ be its 1-subdivision. Use @thm:drch-turan-bipartite to prove that $\operatorname{ex}(n, F') < (f + q) \, n^{3/2}$. Deduce that $\operatorname{ex}(n, F') = O(n^{3/2})$ for each fixed $F$.
:::

::: exercise exr:drch-subdivision-random {level=2}
Let $t \ge 1$ be an integer, and let $p = n^{-1/2 - 1/(2t)}$.

1. Show that the 1-subdivision of $K_{2t+2}$ has $v = (t + 1)(2t + 3)$ vertices and $e = (2t + 2)(2t + 1)$ edges.
2. Show that the expected number of copies of it in $G(n, p)$ is at most $n^v p^e = n^{-(t+1)/t}$.
3. Deduce with Markov's inequality (@thm:markov-inequality) that $G(n, p)$ has no copy with probability at least $1 - n^{-(t+1)/t}$.
:::

::: exercise exr:drch-lean-degrees {level=2 lean=true}
In Mathlib, a finite graph is a `SimpleGraph V` with `[Fintype V]`, and `G.CliqueFree n` says that $G$ has no clique with $n$ vertices.

1. Prove in Lean that a graph with fewer than $n$ vertices is `CliqueFree n`, with `SimpleGraph.cliqueFree_of_card_lt`. Deduce that a graph with a clique of $n$ vertices has at least $n$ vertices, and explain why this gives $r(H) \ge \lvert V(H) \rvert$.
2. With `G.degree v` for the degree of `v`, state and prove that
$$ \frac{\bigl( \sum_v d(v) \bigr)^{t+1}}{n^t} \le \sum_v d(v)^{t+1} $$
over the reals, where $n$ is the number of vertices. Use `pow_sum_div_card_le_sum_pow`. Then replace the sum of the degrees by $2e$ with `SimpleGraph.sum_degrees_eq_twice_card_edges`, and explain which step of the proof of @thm:drch-lemma this is.
:::

::: exercise exr:drch-compute-t {level=2 compute=true}
Use `RandomBipartite`, `Choose` and `BipartiteBound` of `examples/D4/dependent`. Draw one random bipartite graph with 100 vertices in each part and $p = 1/2$. For $r = 2$, $m = 10$ and $t = 1, \dots, 5$, run `Choose` with the pool $Y$ for 40 seeds, and compare the mean of $\lvert U \rvert$ with the bound @eq:drch-bipartite. Which $t$ gives the largest sets? Is the bound a good guide to the best $t$?
:::

::: exercise exr:drch-no-repetition {level=3}
Change the proof of @thm:drch-lemma so that $T$ is a uniform random set of $t$ distinct vertices, with $t \le n$.

1. Show that $\mathbb{P}(S \subseteq A) = \binom{\lvert N(S) \rvert}{t} / \binom{n}{t}$, and that this is at most $(\lvert N(S) \rvert / n)^t$.
2. Prove that $G$ has a set $U$ as in the lemma with at least $\sum_v \binom{d(v)}{t} / \binom{n}{t} - \binom{n}{r} (m/n)^t$ vertices.
3. Let $G$ be $d$-regular. Show that the new first term is at most $d^t / n^{t-1}$, so that the choice with repetition gives a bound at least as large.
:::

::: exercise exr:drch-bipartite-host {level=3}
Let $H$ be as in @thm:drch-turan-bipartite, with $r \le a$. Let $G$ be a bipartite graph with parts $X$ and $Y$ of $n$ vertices each and at least $2h \, n^{2 - 1/r}$ edges. Use @eq:drch-bipartite to prove that $G$ contains a copy of $H$ with $A$ in $X$ and $B$ in $Y$.
:::

::: exercise exr:drch-cube-basic {level=3}
Let $d \ge 2$, $N = 2^{3d}$, $t = \lceil 3d/2 \rceil$, $m = 2^d$ and $a = 2^{d-1}$. Let $G$ be the graph of the color with more edges in a 2-coloring of $K_N$. Show that @eq:drch-condition holds for $G$ with $r = d$, and deduce that $r(Q_d) \le 2^{3d}$.
:::

::: exercise exr:drch-subdivision-general {level=3}
Let $F$ be a graph with $f \ge 2$ vertices and $q$ edges. Let $G$ have $n$ vertices and at least $\varepsilon n^2$ edges, and suppose that $f + q \le \varepsilon^3 n$ and $f \le \varepsilon \sqrt{n}$. Prove that $G$ contains the 1-subdivision of $F$.
:::

::: exercise exr:drch-degenerate-embed {level=4 source=foxsudakov2011}
Fox and Sudakov embed degenerate graphs with two rich sets [@foxsudakov2011, Lemma 7.1]. Let $G$ have sets $U_1$ and $U_2$ of vertices such that, for $k = 1, 2$, every set of at most $r$ vertices of $U_k$ has at least $n$ common neighbors in $U_{3-k}$. Prove that $G$ contains every $r$-degenerate bipartite graph with $n$ vertices.
:::

::: exercise exr:drch-tight-subdivision {level=4 source=foxsudakov2011}
Fox and Sudakov prove the bound of Alon, Krivelevich and Sudakov by a weighted count [@foxsudakov2011, Theorem 8.1]. Let $G$ have a set $U$ of $k$ vertices such that, for each $i$ with $1 \le i \le \binom{k}{2}$, fewer than $i$ pairs of $U$ have fewer than $i$ common neighbors outside $U$. Prove that $G$ contains the 1-subdivision of $K_k$. Then prove that each graph with $n$ vertices and $\varepsilon n^2$ edges has such a set with $k$ of order $\varepsilon \sqrt{n}$.
:::
