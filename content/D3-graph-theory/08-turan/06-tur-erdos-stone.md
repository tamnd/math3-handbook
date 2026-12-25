---
title: The Erdős-Stone theorem
---

For $H = K_{r+1}$ the extremal number is about $(1 - \frac{1}{r}) \frac{n^2}{2}$, and for bipartite $H$ it is $o(n^2)$. One number decides the answer for every graph $H$: its chromatic number.

## The theorem

Write $K_{r+1}(t)$ for the complete $(r+1)$-partite graph with all parts of size $t$, which is $T_{r+1}((r+1)t)$. It is a large graph with $\chi = r + 1$.

::: theorem thm:tur-erdos-stone (The Erdős-Stone theorem) {lean="none: this library has only the form with a minimum degree, not the form with a number of edges"}
Let $r \ge 1$, $t \ge 1$ and $\varepsilon > 0$. There is an $n_0$ such that every graph on $n \ge n_0$ vertices with at least $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ edges contains $K_{r+1}(t)$.
:::

Turán's theorem says that $(1 - \frac{1}{r}) \frac{n^2}{2}$ edges are about enough for one $K_{r+1}$. The Erdős-Stone theorem says that $\varepsilon n^2$ more edges give a blown-up $K_{r+1}$ with parts as large as we like. We do not prove it here. The proof in D7 Extremal Combinatorics, Chapter 2 counts complete subgraphs in the spirit of @thm:tur-kst. Chapter 5 of that volume gives a second proof with the regularity lemma.

::: theorem thm:tur-erdos-simonovits (Erdős and Simonovits) {lean="none: Mathlib has the Erdős-Stone-Simonovits theorem only as an asymptotic equivalence with the Turán density, without its explicit value"}
Let $H$ be a graph with at least one edge, and let $\chi(H) = r + 1$. Then
$$ \operatorname{ex}(n, H) = \left(1 - \frac{1}{r} + o(1)\right) \frac{n^2}{2} . $$
:::

::: proof
The Turán graph $T_r(n)$ is $r$-colorable, with one color for each part. Every subgraph of it is $r$-colorable too, so $T_r(n)$ does not contain $H$. It contains $T_r(r \lfloor n/r \rfloor)$, so with @prop:tur-edge-count,
$$ \operatorname{ex}(n, H) \ge t_r(n) \ge \left(1 - \frac{1}{r}\right) \frac{(n - r)^2}{2} = \left(1 - \frac{1}{r} - o(1)\right) \frac{n^2}{2} . $$
For the upper bound, color $H$ with $r + 1$ colors. Its $|V(H)| = t$ vertices then lie in $r + 1$ independent sets of size at most $t$, so $H$ is a subgraph of $K_{r+1}(t)$. By @thm:tur-erdos-stone, for each $\varepsilon > 0$ and all large $n$, a graph with $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ edges contains $K_{r+1}(t)$ and so $H$. So $\operatorname{ex}(n, H) < (1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ for all large $n$.
:::

## Turán density

The ratio $\operatorname{ex}(n, H) / \binom{n}{2}$ is the largest edge density of an $H$-free graph on $n$ vertices. It does not increase with $n$. Take an $H$-free graph $G$ on $n$ vertices with $\operatorname{ex}(n, H)$ edges, and remove each vertex in turn. Each edge survives in $n - 2$ of the $n$ graphs $G - v$, and each $G - v$ is $H$-free, so $n \operatorname{ex}(n - 1, H) \ge (n - 2) \operatorname{ex}(n, H)$. Divide by $n(n-1)(n-2)/2$ to get the claim. So the limit below exists.

::: definition def:tur-turan-density (Turán density)
The **Turán density** of a graph $H$ is
$$ \pi(H) = \lim_{n \to \infty} \frac{\operatorname{ex}(n, H)}{\binom{n}{2}} . $$
:::

::: lean def:tur-turan-density
:::

By @thm:tur-erdos-simonovits, $\pi(H) = 1 - \frac{1}{\chi(H) - 1}$ for every $H$ with an edge. So $\pi(K_3) = \pi(C_5) = \pi(\text{Petersen graph}) = \frac{1}{2}$, $\pi(K_4) = \frac{2}{3}$, and $\pi(H) = 0$ for bipartite $H$. The values $1 - 1/r$ are the only possible densities. @fig:tur-erdos-stone shows the densities for three graphs.

::: figure fig:tur-erdos-stone {fig=d3-tur-erdos-stone width=0.75}
The density $\operatorname{ex}(n, H)/\binom{n}{2}$ for $4 \le n \le 40$. For $K_4$ and $K_3$ the exact values $t_3(n)$ and $\lfloor n^2/4 \rfloor$ fall to the limits $2/3$ and $1/2$. For $C_4$ the curve is the upper bound of @exr:tur-reiman, and the dots are the polarity graphs $\operatorname{ER}_2$, $\operatorname{ER}_3$, $\operatorname{ER}_5$; both tend to 0.
:::

The theorem settles the first order of $\operatorname{ex}(n, H)$ for all non-bipartite $H$. For bipartite $H$ it only says $\operatorname{ex}(n, H) = o(n^2)$, and the true order is the open part of the subject. Erdős and Simonovits conjectured that for every bipartite $H$ there is a rational $\gamma \in [1, 2)$ with $\operatorname{ex}(n, H) = \Theta(n^{\gamma})$. The section before showed $\gamma = 3/2$ for $C_4$.

::: check chk:tur-erdos-stone
1. Find $\pi(H)$ for the wheel $W_5$ (a 5-cycle and a vertex joined to all of it) and for the cube $Q_3$.
2. Use @thm:tur-erdos-simonovits to find $\lim_n \operatorname{ex}(n, K_{3,3,3}) / n^2$.
3. Give a graph $H$ with $\pi(H) = \pi(K_3)$ that contains $K_3$ and is not $K_3$.
:::
