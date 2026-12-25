---
title: What is open and what is claimed
---

## Forcing graphs

For the 4-cycle more is true than the inequality @eq:glim-four-cycle. Equality holds only for constants (@exr:glim-c4-equality), and this is why two numbers decide whether a sequence of graphs is quasirandom.

::: definition def:glim-forcing (Forcing graph)
A graph $H$ is a **forcing graph** if every graphon $W$ with $t(H, W) = t(K_2, W)^{e(H)}$ is constant almost everywhere.
:::

There is an equivalent form for graphs. Let $G_n$ be graphs whose numbers of vertices tend to infinity, with $t(K_2, G_n) \to p$ and $t(H, G_n) \to p^{e(H)}$. By compactness, as in the proof of @prop:glim-quasirandom, and by @thm:glim-sampling, $H$ is a forcing graph if and only if each such sequence is quasirandom with the density $p$, for each $p \in [0, 1]$.

::: proposition prop:glim-forcing (Forcing graphs are special)
Let $H$ be a forcing graph. Then $H$ has the Sidorenko property, is bipartite, and contains a cycle.
:::

::: proof
If $H$ is a forest, then $t(H, W) = t(K_2, W)^{e(H)}$ for the graphon $W$ of $K_2$, because all its degrees are $\frac{1}{2}$ (see the second question of @sec:glim-sidorenko). This graphon is not constant. So $H$ contains a cycle, and in particular a vertex of degree at least 2.

Suppose that $H$ does not have the Sidorenko property. Then there is a graphon $W_0$ with $t(H, W_0) < p^{e(H)}$ for $p = t(K_2, W_0)$, and $0 < p < 1$. Let $a = \sqrt{p}$, and let $W_1$ be 1 on $[0, a]^2$ and 0 elsewhere. Its edge density is $p$. Let $r$ be the number of vertices of $H$ that are not isolated. Then $r < 2 e(H)$, and $t(H, W_1) = a^r > a^{2 e(H)} = p^{e(H)}$. All graphons $(1 - s) W_0 + s W_1$ with $0 \le s \le 1$ have the edge density $p$, and the density of $H$ is a polynomial in $s$. So for some $s$ with $0 < s < 1$ it is $p^{e(H)}$. As $H$ is a forcing graph, $(1 - s) W_0 + s W_1 = p$ almost everywhere. So $W_0 < p$ almost everywhere on the square $[0, a]^2$, and $W_0 > p$ almost everywhere outside. The same argument with $[1 - a, 1]^2$ in place of $[0, a]^2$ gives $W_0 < p$ on that square and $W_0 > p$ outside. The two squares differ by a set of positive area, since $0 < a < 1$. This is a contradiction. So $H$ has the Sidorenko property, and by @exr:glim-bipartite it is bipartite.
:::

The *forcing conjecture* of J. Skokan and L. Thoma says the converse: every bipartite graph with a cycle is a forcing graph. By the proposition and @prop:glim-sidorenko-basic for forests it would imply Sidorenko's conjecture.

## What is known

Both statements are conjectures. In addition to the cases with a proof in this chapter, the literature has the following results.

- H. Hatami proved the Sidorenko property for hypercubes and for other graphs whose densities define a norm [@hatami2010]. @exr:glim-cube is the smallest new case.
- D. Conlon, J. Fox and B. Sudakov proved @thm:glim-cfs and derived an approximate form of the conjecture for all bipartite graphs. For a large class of bipartite graphs they also proved the forcing property [@conlonfoxsudakov2010].
- D. Conlon, J. H. Kim, C. Lee and J. Lee proved the property for graphs with certain tree decompositions, for subdivisions of certain graphs, and for the product of an even cycle with a graph that has the property [@conlonkim2018].
- D. Conlon and J. Lee proved it for bipartite graphs in which the numbers of the vertices of each degree on one side satisfy a condition of divisibility. So each bipartite graph has a blow-up of one side with the property [@conlonlee2021].

A preprint of OpenAI with the date September 23, 2026 claims that Sidorenko's conjecture is false [@openai2026i]. It gives a connected bipartite graph with 35 vertices and 66 edges, and claims that its density in some finite graph is smaller than the bound @eq:glim-sidorenko. It also claims that this graph disproves the forcing conjecture. The preprint is not refereed. Its authors also claim a formal proof in Lean for the first statement, but not for the second. In December 2026 we know of no refereed proof or refutation. So this book treats both statements as conjectures, and no argument here uses the claim.

## Exchangeable arrays

Graphons have a second origin in probability theory. In an infinite W-random graph (@def:glim-random-graph) the entries $X_{ij}$ of the adjacency matrix are random variables whose joint distribution does not change when we rename the vertices. D. Aldous studied random arrays whose distribution does not change under permutations of the rows and of the columns. He proved that each such array has the same distribution as an array $X_{ij} = F(\alpha, \xi_i, \eta_j, \lambda_{ij})$ with a function $F$ and independent uniform variables $\alpha$, $\xi_i$, $\eta_j$, $\lambda_{ij}$ [@aldous1981]. For symmetric arrays of zeros and ones there is a similar form, with the same permutation for rows and columns. P. Diaconis and S. Janson showed that this is the same theory as that of graph limits [@diaconisjanson2008]. Take a random infinite graph whose distribution does not depend on the names of the vertices. It is a mixture of the graphs $\mathbb{G}(\infty, W)$: first $W$ is chosen at random, and then the graph. This generalizes de Finetti's theorem on exchangeable sequences. We state these results and do not prove them.

A third description uses only the densities. The map $H \mapsto t(H, W)$ for a graphon $W$ is a list of numbers, and by @thm:glim-equivalence it determines $W$ up to cut distance 0. Chapter 10 works with such lists in place of the graphon.

::: check chk:glim-status
1. Why is no graph without a cycle a forcing graph?
2. The triangle is not a forcing graph, by @prop:glim-forcing. Check this directly: let $r_1 = 1$ on $[0, \frac{1}{2})$ and $-1$ elsewhere, let $r_2 = 1$ on $[0, \frac{1}{4}) \cup [\frac{1}{2}, \frac{3}{4})$ and $-1$ elsewhere, and let $W(x, y) = \frac{1}{2} + \frac{1}{4} r_1(x) r_1(y) - \frac{1}{4} r_2(x) r_2(y)$. Show that $t(K_3, W) = \frac{1}{8}$.
3. In the array $X_{ij}$ of an infinite W-random graph, which of the variables of the formula of Aldous does the graphon use?
:::
