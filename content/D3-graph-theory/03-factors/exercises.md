---
title: Exercises
---

::: exercise exr:fctr-small {level=1}
1. Find a 1-factorization of $K_4$ and of $K_{3,3}$.
2. Show that every 2-factor of $K_5$ is a Hamiltonian cycle, and find a Hamiltonian decomposition of $K_5$.
3. Show that no perfect matching of $K_4$ avoids the three edges of a triangle. So the number two in @thm:fctr-schonberger cannot be raised to three.
:::

::: exercise exr:fctr-figures {level=1 compute=true}
Use `examples/D3/factors` to check the figures of this chapter.

1. Print `Walecki(3)` and compare the cycles with @fig:fctr-walecki.
2. Build the octahedron of @fig:fctr-euler-split and split it with `TwoFactorization`. Is the result the factorization of @fig:fctr-two-factor?
3. Run `FFactor` on the Petersen graph with $f(v) = 1$ and with $f(v) = 2$ for all $v$, and check the degrees of the factors.
:::

::: exercise exr:fctr-claw-check {level=1}
Which of these graphs are claw-free: the cycle $C_n$, the complete graph $K_n$, the complete bipartite graph $K_{2,2}$, the cube $Q_3$, and the line graph of $K_4$?
:::

::: exercise exr:fctr-count-k6 {level=2}
Show that $K_6$ has exactly six 1-factorizations. Count first the perfect matchings that contain the edge $01$, and then the 1-factorizations of $K_6$ minus one of them.
:::

::: exercise exr:fctr-hamiltonian-cubic {level=2}
Prove that every cubic graph with a Hamiltonian cycle is 1-factorable.
:::

::: exercise exr:fctr-gadget-count {level=2}
Let $f(v) \le \deg_G(v)$ for all $v$. Show that each $f$-factor of $G$ comes from exactly $\prod_v (\deg_G(v) - f(v))!$ perfect matchings of $G_f$ in the proof of @thm:fctr-gadget. How many perfect matchings of $G_f$ belong to one perfect matching of a cubic graph with $n$ vertices?
:::

::: exercise exr:fctr-claw-critical {level=2}
Prove that every 2-connected claw-free graph with an odd number of vertices is factor-critical (@def:gmat-factor-critical).
:::

::: exercise exr:fctr-paths-two {level=2}
Let $H$ be a connected graph with an even number of edges. Prove that the edges of $H$ split into paths of length 2. Use @thm:fctr-sumner for the line graph of $H$.
:::

::: exercise exr:fctr-erdos-gallai-small {level=2 compute=true}
Decide with @thm:fctr-erdos-gallai which of these sequences are the degrees of a simple graph: $3, 3, 2, 2, 2$; $\ 5, 5, 4, 3, 2, 1$; $\ 3, 3, 3, 3, 3, 3$. Draw a graph when there is one. Then check your answers with `FFactor` on $K_n$.
:::

::: exercise exr:fctr-plesnik-sharp {level=3}
Let $r \ge 3$ be odd. Build an $r$-regular, $(r - 2)$-edge-connected graph with an even number of vertices and no perfect matching. So the edge connectivity in @thm:fctr-regular-edge-connected cannot be lowered. Start from @fig:tutte-odd, which is the case $r = 3$.
:::

::: exercise exr:fctr-bipartite-coloring {level=3}
1. Show that a bipartite multigraph with largest degree $\Delta$ is a subgraph of a $\Delta$-regular bipartite multigraph.
2. Deduce Kőnig's edge coloring theorem: every bipartite multigraph has an edge coloring with $\Delta$ colors.
:::

::: exercise exr:fctr-petersen-paper {level=4}
Read the first part of [@petersen1891]. Petersen studied graphs to answer a question on polynomials. Explain the link, and why a spanning subgraph is called a factor.
:::

::: exercise exr:fctr-tutte-paper {level=4}
Prove the necessity in @thm:fctr-f-factor: let $H$ be an $f$-factor, and show that each odd component $C$ of $G - S - T$ has an edge of $H$ to $S$ or an edge of $G - H$ to $T$. Then read how [@tutte1954] proves the sufficiency from the gadget.
:::

::: exercise exr:fctr-sumner-square {level=4}
The *square* $G^2$ of a graph $G$ has the vertices of $G$, and two vertices are adjacent when their distance in $G$ is 1 or 2. Sumner proved in [@sumner1974] that the square of a connected graph with an even number of vertices has a perfect matching.

1. Show that the square of a connected graph need not be claw-free, so this does not follow from @thm:fctr-sumner.
2. Prove the theorem. Take a spanning tree, and pair a leaf of largest depth with a sibling or with its parent.
:::
