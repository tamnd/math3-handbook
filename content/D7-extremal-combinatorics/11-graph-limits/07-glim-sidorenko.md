---
title: Sidorenko's conjecture
---

## An inequality for all graphons

In @ex:glim-product the graphon $xy$ had more 4-cycles than the constant with the same edge density. This is true for every graphon. By the inequality of Cauchy and Schwarz, used twice,
$$ t(C_4, W) = \int \Big( \int_0^1 W(x, z) W(y, z) \, dz \Big)^2 dx \, dy \ge \Big( \int_0^1 d_W(z)^2 \, dz \Big)^2 \ge \Big( \int_0^1 d_W(z) \, dz \Big)^4 = t(K_2, W)^4 . $$ {#eq:glim-four-cycle}
@fig:glim-sidorenko shows many graphons. Which other graphs $H$ have this property?

::: figure fig:glim-sidorenko {fig=d7-glim-sidorenko width=0.7}
Edge density $p$ (to the right) and density of the 4-cycle (upward) for 400 random step functions with 2 to 5 blocks, for $W(x, y) = xy$ at $(\frac{1}{4}, \frac{1}{81})$ and for the graphon of $K_2$ at $(\frac{1}{2}, \frac{1}{8})$. All points lie on or above the curve $p^4$, which belongs to the constants.
:::

::: definition def:glim-sidorenko (Sidorenko property)
A graph $H$ has the **Sidorenko property** if for every graphon $W$
$$ t(H, W) \ge t(K_2, W)^{e(H)} . $$ {#eq:glim-sidorenko}
Here $0^0 = 1$, so a graph without an edge has the property.
:::

The right side is $t(H, p)$ for the constant $p = t(K_2, W)$. So the property says that among all graphons with the edge density $p$ the constant has the smallest density of $H$. Isolated vertices of $H$ change nothing on both sides. For $p = 0$ and $e(H) \ge 1$ the inequality is trivial. By @thm:glim-sampling and @thm:glim-counting the property holds for all graphons if and only if $t(H, G) \ge t(K_2, G)^{e(H)}$ for all finite graphs $G$ with at least one vertex.

A graph with an odd cycle does not have the property: the graphon of $K_2$ has the edge density $\frac{1}{2}$ and the density 0 for each graph $H$ that is not bipartite (@exr:glim-bipartite). A. Sidorenko conjectured that there is no other obstacle [@sidorenko1993]. This is **Sidorenko's conjecture**: every bipartite graph has the Sidorenko property. @sec:glim-status describes its state.

::: example ex:glim-path-holder (The path with three edges)
Let $L$ be the path with three edges, $W$ a graphon with $p = t(K_2, W) > 0$, and $d = d_W$. If we integrate over the two ends of the path, we get $t(L, W) = \int d(x) W(x, y) d(y) \, dx \, dy$. Now write $W = f g$ with
$$ f = \big( d(x) W(x, y) d(y) \big)^{1/3} , \qquad g = \Big( \frac{W(x, y)^2}{d(x) d(y)} \Big)^{1/3} , $$
and $g = 0$ where $d(x) d(y) = 0$. There $W = 0$, except on a null set. Hölder's inequality (@thm:lsp-holder) with the exponents $3$ and $\frac{3}{2}$ gives $p = \int W \le t(L, W)^{1/3} \big( \int g^{3/2} \big)^{2/3}$. Here $g^{3/2} = \frac{W(x, y)}{\sqrt{d(x) d(y)}}$, and by the inequality of Cauchy and Schwarz
$$ \int \frac{W(x, y)}{\sqrt{d(x) d(y)}} \, dx \, dy \le \Big( \int \frac{W(x, y)}{d(x)} \, dx \, dy \Big)^{1/2} \Big( \int \frac{W(x, y)}{d(y)} \, dx \, dy \Big)^{1/2} \le 1 , $$
where the integrals run over the points with $d(x) d(y) > 0$. So $t(L, W) \ge p^3$.
:::

This trick needs a new idea for each graph. The next method is systematic.

## Logarithms

We compare the integral $t(H, W)$ with a probability density $f$ that we may choose. A *probability density* on $[0, 1]^m$ is a Borel function $f \ge 0$ with $\int f = 1$.

::: lemma lem:glim-log (Two facts on logarithms)
Let $f$ and $g$ be probability densities on $[0, 1]^m$.

1. $\int_{\{g > 0\}} g \log g$ exists, and it lies in $[0, \infty]$.
2. Let $F \ge 0$ be a Borel function on $[0, 1]^m$ with $\int F < \infty$ and $F > 0$ on $\{f > 0\}$. Then the integral on the right exists in $[-\infty, \infty)$, and
$$ \log \int F \ge \int_{\{f > 0\}} f \log \frac{F}{f} . $$ {#eq:glim-log}
:::

::: proof
We use $\log u \le u - 1$ for $u > 0$. With $\frac{1}{u}$ in place of $u$ it gives $u \log u \ge u - 1$.

*Part 1.* On $\{g > 0\}$ we have $g \log g \ge g - 1$. So the negative part has a finite integral, and the integral is at least $1 - \lvert \{g > 0\} \rvert \ge 0$.

*Part 2.* Let $c = \int F$, which is positive. On $\{f > 0\}$ we have $f \log \frac{F}{c f} \le f \big( \frac{F}{cf} - 1 \big) = \frac{F}{c} - f$. The integral of the right side is at most $1 - 1 = 0$. So $\int_{\{f > 0\}} f \log \frac{F}{f} - \log c \le 0$.
:::

Part 1 says that a density $g$ that is not constant has, on the average for its own distribution, values above 1. Part 2 is Jensen's inequality for the logarithm.

Let $W$ be a graphon with $p = t(K_2, W) > 0$. The function $m(x) = \frac{d_W(x)}{p}$ is a probability density on $[0, 1]$. We choose a random edge: the pair $(x, y)$ with the density $\frac{W(x, y)}{p}$. Then $x$ and $y$ both have the density $m$, and for given $x$ the point $y$ has the density
$$ \kappa(y \mid x) = \frac{W(x, y)}{d_W(x)} \quad \text{if } d_W(x) > 0 , \qquad \kappa(y \mid x) = 0 \quad \text{if } d_W(x) = 0 . $$ {#eq:glim-kernel}

::: proposition prop:glim-sidorenko-basic (Trees, even cycles, complete bipartite graphs)
These graphs have the Sidorenko property: every forest, every cycle of even length, and every complete bipartite graph $K_{r,s}$ with $r, s \ge 1$. The disjoint union of graphs with the property has the property.
:::

::: proof
The last claim follows from @eq:glim-disjoint-union. Let $p = t(K_2, W) > 0$.

*Trees.* By the last claim, trees are enough for forests. Let $T$ be a tree with at least one edge, and let $D(v) \ge 1$ be the degree of the vertex $v$. On the set where all $m(x_v)$ are positive let
$$ f(x) = p^{-e(T)} \prod_{uv \in E(T)} W(x_u, x_v) \prod_{v \in V(T)} m(x_v)^{1 - D(v)} , $$
and let $f = 0$ elsewhere. We integrate over $x_l$ for a leaf $l$ with the neighbor $u$. Only $W(x_u, x_l)$ depends on $x_l$, and its integral is $d_W(x_u) = p \, m(x_u)$. So the result is the function $f$ of the tree $T - l$. We can remove leaves until one vertex $v$ is left, and $v$ can be any vertex. The function $f$ of the tree with one vertex is $m(x_v)$. So $f$ is a probability density, and each $x_v$ has the density $m$. For $F = \prod_{uv} W(x_u, x_v)$ we have $\frac{F}{f} = p^{e(T)} \prod_v m(x_v)^{D(v) - 1}$ on $\{f > 0\}$. By @lem:glim-log
$$ \log t(T, W) \ge e(T) \log p + \sum_{v} \big( D(v) - 1 \big) \int_{\{m > 0\}} m \log m \ge e(T) \log p . $$

*Even cycles.* For $k \ge 2$ let $W_k(x, y)$ be the integral of the product of $W$ over the edges of a path with $k$ edges from $x$ to $y$, over its inner vertices. Two such paths form the cycle $C_{2k}$. So $t(C_{2k}, W) = \int W_k^2 \ge \left( \int W_k \right)^2 \ge (p^k)^2$, by the result for the path.

*Complete bipartite graphs.* Fix the points $x_1, \dots, x_r$ of one side. The $s$ points of the other side are independent, so
$$ t(K_{r,s}, W) = \int \Big( \int_0^1 \prod_{i=1}^r W(x_i, y) \, dy \Big)^s dx \ge \Big( \int_0^1 d_W(y)^r \, dy \Big)^s \ge p^{rs} . $$
Both steps are the inequality of Jensen, for the functions $u^s$ and $u^r$.
:::

## A vertex joined to the whole other side

::: theorem thm:glim-cfs (Conlon, Fox and Sudakov)
Let $H$ be a bipartite graph with the sides $A$ and $B$, and let a vertex $a_0 \in A$ be adjacent to all vertices of $B$. Then $H$ has the Sidorenko property.
:::

@fig:glim-dominating-vertex shows such a graph.

::: figure fig:glim-dominating-vertex {fig=d7-glim-dominating-vertex width=1}
The choice of the points in the proof of @thm:glim-cfs, for $A = \{a_0, a_1, a_2\}$ and $B = \{b_1, b_2, b_3, b_4\}$, where $a_1$ is adjacent to $b_1, b_2, b_3$ and $a_2$ to $b_3, b_4$. (a) Choose $x_{a_0}$. (b) For given $x_{a_0}$ choose the points of $B$, independently. (c) For each other vertex $a$ choose $x_a$ for given points of its neighbors $N(a)$, as a new copy of $x_{a_0}$. The new edges are red, and the points that are not yet chosen are gray rings.
:::

::: proof
Plan: we choose the points $x_a$, $y_b$ in the order of the figure, so that each edge of $H$ is a random edge of $W$. This gives a density $f$. Then @lem:glim-log compares $f$ with the product of the values of $W$, and each term that remains has a sign.

*Preparation.* We may remove isolated vertices from $H$, and suppose that $B$ is not empty. Now each set $N(a)$ is nonempty, and $N(a_0) = B$. Let $n_a = \lvert N(a) \rvert$, so that $e(H) = \sum_a n_a$. Let $W$ be a graphon with $p = t(K_2, W) > 0$, and let $m$ and $\kappa$ be as above. For a nonempty set $S \subseteq B$ and $y \in [0, 1]^S$ let
$$ g_S(y) = \int_0^1 m(x) \prod_{b \in S} \kappa(y_b \mid x) \, dx . $$
This is the density of $(y_b)_{b \in S}$ if we choose $x$ with the density $m$ and then all $y_b$ independently with the density $\kappa(\cdot \mid x)$. In particular $\int g_S = 1$. If $S \subseteq S'$ and we integrate $g_{S'}$ over the $y_b$ with $b \notin S$, we get $g_S$.

*The density.* For $x \in [0, 1]^A$ and $y \in [0, 1]^B$ let $y_{N(a)}$ be the part of $y$ with indices in $N(a)$, and let
$$ f(x, y) = m(x_{a_0}) \prod_{b \in B} \kappa(y_b \mid x_{a_0}) \ \prod_{a \ne a_0} \frac{m(x_a) \prod_{b \in N(a)} \kappa(y_b \mid x_a)}{g_{N(a)}(y_{N(a)})} . $$ {#eq:glim-coupling}
A quotient with the denominator 0 counts as 0. The integral of the quotient for $a$ over $x_a$ is 1 if $g_{N(a)}(y_{N(a)}) > 0$. The integral of the first part over $x_{a_0}$ is $g_B(y)$. The set of the $y$ with $g_{N(a)}(y_{N(a)}) = 0$ has the integral 0 for $g_B$, because $g_{N(a)}$ is what remains of $g_B$ after the integration over the other variables. So $\int f = 1$. In the same way we see: if $(x, y)$ has the density $f$, then $y$ has the density $g_B$, $y_{N(a)}$ has the density $g_{N(a)}$, and the pair $(x_a, y_{N(a)})$ has the density $m(x_a) \prod_{b \in N(a)} \kappa(y_b \mid x_a)$. So each $x_a$ has the density $m$.

*The comparison.* Let $F(x, y) = \prod_{ab \in E(H)} W(x_a, y_b)$, so that $\int F = t(H, W)$. Suppose that $f(x, y) > 0$. Then $m(x_a) > 0$ for all $a \in A$, and $W(x_a, y_b) = p \, m(x_a) \, \kappa(y_b \mid x_a) > 0$ for all edges $ab$. So
$$ F = p^{e(H)} \prod_{a \in A} \Big( m(x_a)^{n_a} \prod_{b \in N(a)} \kappa(y_b \mid x_a) \Big) , \qquad \frac{F}{f} = p^{e(H)} \prod_{a \in A} m(x_a)^{n_a - 1} \prod_{a \ne a_0} g_{N(a)}(y_{N(a)}) . $$
We take logarithms and integrate with the density $f$. By part 1 of @lem:glim-log for $m$ and for $g_{N(a)}$ each term has an integral in $[0, \infty]$, except for the constant $e(H) \log p$. So the integral of the sum is the sum of the integrals, and part 2 gives
$$ \log t(H, W) \ge e(H) \log p + \sum_{a \in A} (n_a - 1) \int_{\{m > 0\}} m \log m + \sum_{a \ne a_0} \int_{\{g_{N(a)} > 0\}} g_{N(a)} \log g_{N(a)} \ge e(H) \log p . $$
This is @eq:glim-sidorenko.
:::

Where does the proof use $a_0$? Without it, we would need a density for the points of $B$ for which each group $y_{N(a)}$ has the density $g_{N(a)}$. For a vertex $a_0$ that is joined to all of $B$ the density $g_B$ does this for all $a$ at the same time. For the 3-cube no vertex is joined to all vertices of the other side. There another way works (@exr:glim-cube).

::: check chk:glim-sidorenko
1. Which of these graphs have the Sidorenko property by @prop:glim-sidorenko-basic or @thm:glim-cfs: the path with 10 edges, the 5-cycle, $K_{3,3}$ without one edge, and the 6-cycle with one long diagonal?
2. Let $W$ be a graphon in which all degrees $d_W(x)$ are equal to $p$. Show that $t(T, W) = p^{e(T)}$ for every tree $T$.
3. Let $G$ be a graph with 100 vertices and 1000 edges. Give a lower bound for $t(K_{2,3}, G)$ and for the number of homomorphisms from $K_{2,3}$ to $G$.
:::
