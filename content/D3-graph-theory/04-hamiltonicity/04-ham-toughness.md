---
title: Toughness
---

D1 gave a test that a Hamiltonian graph must pass (@prop:conn-hamilton-components): the removal of $k \ge 1$ vertices leaves at most $k$ components. Chvátal turned the test into a number [@chvatal1973]. For a graph $H$, let $c(H)$ be the number of its components.

::: definition def:ham-toughness (Toughness)
Let $G$ be a graph that is not complete. The **toughness** of $G$ is
$$ t(G) = \min \frac{\lvert S \rvert}{c(G - S)} , $$
where the minimum runs over the sets $S$ of vertices with $c(G - S) \ge 2$. For a complete graph, $t(K_n) = \infty$. A graph is *$t$-tough* if $t(G) \ge t$.
:::

::: lean def:ham-toughness
:::

So $G$ is $t$-tough when the removal of any set $S$ leaves at most $\lvert S \rvert / t$ components, or one component. A graph that is not connected has $t(G) = 0$, with $S$ empty. A set $S$ with $\lvert S \rvert = \kappa(G)$ that separates $G$ gives $t(G) \le \kappa(G)/2$.

::: theorem thm:ham-tough-necessary (Hamiltonian graphs are 1-tough)
Every Hamiltonian graph is 1-tough. Every traceable graph satisfies $c(G - S) \le \lvert S \rvert + 1$ for every set $S$ of vertices.
:::

::: proof
Let $S$ be a set of vertices with $c(G - S) \ge 2$. Then $S$ is not empty, since a Hamiltonian graph is connected, and @prop:conn-hamilton-components gives $c(G - S) \le \lvert S \rvert$. So $\lvert S \rvert / c(G - S) \ge 1$. For a traceable graph, remove the vertices of $S$ from a Hamiltonian path. The path falls into at most $\lvert S \rvert + 1$ pieces, and each component of $G - S$ contains one of them.
:::

::: lean thm:ham-tough-necessary
:::

@fig:ham-toughness shows a graph that fails the test. Its two colored vertices $s$ and $t$ leave three components, so $t(G) \le 2/3$, and $G$ has no Hamiltonian cycle. It does have a Hamiltonian path, in line with the second part of the theorem.

::: figure fig:ham-toughness {fig=d3-ham-toughness width=0.6}
A graph with $t(G) \le 2/3$. The set $S = \{s, t\}$ leaves three components: the triangle $abc$, the edge $de$ and the vertex $f$. So $G$ is not Hamiltonian, but it has a Hamiltonian path.
:::

## The Petersen graph

The converse of @thm:ham-tough-necessary fails, and the Petersen graph shows it. Take an independent set $S$ of 4 vertices, the largest size possible. Each vertex of $S$ has three neighbours, and the $12$ edges at $S$ are distinct. The other $6$ vertices keep $15 - 12 = 3$ edges. Each of the 6 vertices keeps at least one of them, since a vertex with all three neighbours in $S$ would extend $S$ to an independent set of 5. So the 3 edges form a perfect matching, and $c(G - S) = 3$. This gives $t \le 4/3$.

The function `Toughness` of `examples/D3/hamilton` tries all $2^{10}$ sets and finds no smaller ratio, so the Petersen graph has toughness exactly $4/3$. It is more than 1-tough, and @sec:ham-obstructions proves that it has no Hamiltonian cycle. The function runs in time proportional to $2^n (n + m)$, so it serves for small graphs only.

## Chvátal's conjecture

Chvátal asked whether a little more toughness is enough.

::: remark rem:ham-chvatal-tough (Chvátal's conjecture)
Chvátal conjectured that there is a number $t_0$ such that every $t_0$-tough graph with at least three vertices is Hamiltonian.
:::

The question is open. For many years $t_0 = 2$ was the natural guess. This value fails.

::: theorem thm:ham-bauer (Bauer, Broersma and Veldman) {lean="none: needs toughness and an explicit family of graphs; the proof is long"}
For every $\varepsilon > 0$ there is a graph without a Hamiltonian cycle whose toughness is at least $9/4 - \varepsilon$.
:::

We do not prove this. The graphs of [@bauer2000] are built from many copies of a small graph. They are glued so that a Hamiltonian cycle of the whole graph would have to pass through one copy in a way that is impossible. So if $t_0$ exists, it is at least $9/4$.

Toughness also gives sufficient conditions for weaker structures. For example, every 1-tough graph $G$ with an even number of vertices has a perfect matching. We check the condition of Tutte's theorem (@thm:gmat-tutte). The graph is connected, so $\operatorname{odd}(G) = 0$. For a nonempty set $S$, either $G - S$ has at most one component, or $\operatorname{odd}(G - S) \le c(G - S) \le \lvert S \rvert$.

::: check chk:ham-toughness
1. Compute $t(C_n)$ for $n \ge 4$, and $t(P_n)$ for $n \ge 3$.
2. Show that $t(G) \le \delta(G)/2$ for a graph that is not complete.
3. Find a Hamiltonian path in the graph of @fig:ham-toughness.
:::
