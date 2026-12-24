---
title: Graphons and densities
---

## The matrix as a function

::: definition def:glim-graphon (Graphon)
A **graphon** is a Borel function $W \colon [0, 1]^2 \to [0, 1]$ with $W(x, y) = W(y, x)$ for all $x, y$. Two graphons that are equal almost everywhere are regarded as the same graphon.
:::

Think of the points of $[0, 1]$ as the vertices of an infinite graph, and of $W(x, y)$ as the probability of the edge $xy$. We draw a graphon like a matrix: $x$ runs from the top to the bottom and $y$ from the left to the right. Sometimes we need values outside $[0, 1]$, for example for a difference of two graphons. A *bounded symmetric function* is a bounded Borel function $U \colon [0, 1]^2 \to \mathbb{R}$ with $U(x, y) = U(y, x)$.

Every graph gives a graphon. Let $G$ have the vertices $1, \dots, n$. Cut $[0, 1]$ into the intervals $I_1, \dots, I_n$ of length $\frac{1}{n}$, from the left to the right, with $I_i = [\frac{i-1}{n}, \frac{i}{n})$ and the point 1 added to $I_n$. Let $W_G(x, y) = 1$ for $x \in I_i$ and $y \in I_j$ if $ij$ is an edge of $G$, and $W_G(x, y) = 0$ if not. @fig:glim-graphon shows an example.

::: figure fig:glim-graphon {fig=d7-glim-graphon width=1}
(a) A graph with the vertices $1, \dots, 5$ and the edges $12, 13, 23, 34, 45$. (b) Its adjacency matrix. (c) The graphon $W_G$, black where the value is 1. The axis of $x$ points down, and the axis of $y$ points to the right.
:::

More generally, let $J_1, \dots, J_k$ be a partition of $[0, 1]$ into intervals. A function that has a constant value on each block $J_i \times J_j$ is a *step function* with these blocks. $W_G$ is a step function with the $n^2$ blocks $I_i \times I_j$ and with the values 0 and 1. It is 0 on the blocks $I_i \times I_i$, because $G$ has no loops.

## Densities of small graphs

Recall from @sec:szrl-quasirandom that $\hom(H, G)$ is the number of maps from the vertices of $H$ to the vertices of $G$ that take each edge of $H$ to an edge of $G$. The number of all maps is $v(G)^{v(H)}$.

::: definition def:glim-hom-density (Homomorphism density)
Let $H$ be a graph, and let $U$ be a bounded symmetric function. The **homomorphism density** of $H$ in $U$ is
$$ t(H, U) = \int_{[0, 1]^{V(H)}} \ \prod_{ab \in E(H)} U(x_a, x_b) \ \prod_{a \in V(H)} dx_a . $$ {#eq:glim-hom-density}
For a graph $G$ with at least one vertex, $t(H, G) = \dfrac{\hom(H, G)}{v(G)^{v(H)}}$.
:::

There is one variable for each vertex of $H$ and one factor for each edge. So $t(H, G)$ is the probability that a random map from $H$ to $G$ takes edges to edges. For a graphon we choose a random point $x_a$ for each vertex $a$ of $H$. Then we make each edge of $H$ present with the probability $W(x_a, x_b)$, all choices independent. $t(H, W)$ is the probability that all edges are present.

If $H$ has no edge, the product is empty and $t(H, U) = 1$. An isolated vertex of $H$ has an integral over a variable that does not occur, so it changes nothing. If $H$ is the disjoint union of $H_1$ and $H_2$, then by @thm:fub-fubini
$$ t(H, U) = t(H_1, U) \, t(H_2, U) . $$ {#eq:glim-disjoint-union}

::: proposition prop:glim-step-density (Densities of step functions)
Let $U$ be a step function with the blocks $J_i \times J_j$, where $J_i$ has the length $\alpha_i$, and with the values $u_{ij}$, for $1 \le i, j \le k$. Then
$$ t(H, U) = \sum_{\theta \colon V(H) \to \{1, \dots, k\}} \ \prod_{a \in V(H)} \alpha_{\theta(a)} \prod_{ab \in E(H)} u_{\theta(a) \theta(b)} . $$ {#eq:glim-step-density}
In particular $t(H, W_G) = t(H, G)$ for each graph $G$ with at least one vertex.
:::

::: proof
The cube $[0, 1]^{V(H)}$ is the union of the boxes $\prod_a J_{\theta(a)}$ over all maps $\theta$. On such a box the integrand has the constant value $\prod_{ab} u_{\theta(a)\theta(b)}$, and the volume of the box is $\prod_a \alpha_{\theta(a)}$. For $U = W_G$ all $\alpha_i$ are $\frac{1}{n}$, and the product of the values is 1 if $\theta$ takes edges to edges, and 0 if not. So the sum is $n^{-v(H)} \hom(H, G)$.
:::

@fig:glim-density shows the sum for the path with two edges. There are $2^3 = 8$ boxes.

::: figure fig:glim-density {fig=d7-glim-density width=1}
The density of the path $P$ with the vertices $a, c, b$ and the edges $ac$, $cb$ in a step function. (a) The function $W$, with blocks of the lengths $\frac{1}{3}$ and $\frac{2}{3}$. (b) The eight choices of the blocks of $a$, $c$, $b$. The width of a bar is the volume of the box, and its height is the product of the two values of $W$. The black area is $t(P, W) = \frac{17}{54} \approx 0.315$.
:::

For the path of the figure there is a shorter way. The *degree* of a point $x$ in a graphon $W$ is
$$ d_W(x) = \int_0^1 W(x, y) \, dy . $$ {#eq:glim-degree}
If we fix the point $x$ of the middle vertex, the two edges are independent, and so $t(P, W) = \int_0^1 d_W(x)^2 \, dx$. In the figure the degrees are $\frac{1}{3} \cdot 1 + \frac{2}{3} \cdot \frac{1}{2} = \frac{2}{3}$ on the first interval and $\frac{1}{3} \cdot \frac{1}{2} + \frac{2}{3} \cdot \frac{1}{2} = \frac{1}{2}$ on the second one. The result is $\frac{1}{3} \cdot \frac{4}{9} + \frac{2}{3} \cdot \frac{1}{4} = \frac{17}{54}$.

## Three limits

::: example ex:glim-product (The graphon xy)
Let $W(x, y) = xy$. The variable $x_a$ occurs in one factor for each edge at $a$, so the integral splits:
$$ t(H, W) = \int \prod_{a} x_a^{d(a)} \, dx = \prod_{a \in V(H)} \frac{1}{d(a) + 1} , $$ {#eq:glim-product-density}
where $d(a)$ is the degree of $a$ in $H$. The edge density is $t(K_2, W) = \frac{1}{4}$. The density of the 4-cycle is $\left( \frac{1}{3} \right)^4 = \frac{1}{81}$. A random graph with the edge density $\frac{1}{4}$ has only $\left( \frac{1}{4} \right)^4 = \frac{1}{256}$. By the inequality of Cauchy and Schwarz no graphon with this edge density can go below this number, and @sec:glim-sidorenko asks for which graphs $H$ the same is true.
:::

::: example ex:glim-half-graph (The half graph)
Let $W(x, y) = 1$ if $x + y \ge 1$ and $W(x, y) = 0$ otherwise. This is the picture (b) of @fig:glim-opening. The edge density is the area $\frac{1}{2}$ of a triangle, and $d_W(x) = x$. The density of the triangle $K_3$ is the volume of the set of the points $(x, y, z)$ in the cube with $x + y \ge 1$, $x + z \ge 1$ and $y + z \ge 1$. Put $x' = 1 - x$, and in the same way $y'$ and $z'$. Then all three sums of two of these numbers are at most 1. Either all three numbers are at most $\frac{1}{2}$, which gives $\frac{1}{8}$, or exactly one of them is a number $s > \frac{1}{2}$ and the other two are at most $1 - s$. So
$$ t(K_3, W) = \frac{1}{8} + 3 \int_{1/2}^1 (1 - s)^2 \, ds = \frac{1}{8} + \frac{1}{8} = \frac{1}{4} . $$

The graphons of the graphs $F_n$ are near $W$. Let $x \in I_i$ and $y \in I_j$. If $i + j \ge n + 2$, then $x + y \ge 1$, and both functions are 1 for $i \ne j$. If $i + j \le n$, both are 0 outside a null set. The functions differ at most on half of each of the $n$ blocks with $i + j = n + 1$ and on the at most $\frac{n}{2}$ blocks with $i = j$ and $i + j \ge n + 2$. So $\lVert W_{F_n} - W \rVert_1 \le \frac{1}{2n} + \frac{1}{2n} = \frac{1}{n}$.

The half graph $H_n$ of @sec:szrl-bounds has the vertices $a_1, \dots, a_n, b_1, \dots, b_n$, and $a_i$ is adjacent to $b_j$ for $i \le j$. In the order $a_n, \dots, a_1, b_1, \dots, b_n$ its matrix has two white blocks, and the other two blocks look like $F_n$, without its white cells on the diagonal. Its limit has the edge density $\frac{1}{4}$ and no triangle. If we identify $a_{n+1-i}$ with $b_i$ for each $i$ and delete the loops, we get $F_n$. This is the folding in its name.
:::

::: example ex:glim-growing (The growing graph)
The chance of an edge between the vertices $i < j$ of the growing graph is $\frac{i}{j}$. If $\frac{i}{n}$ is near $x$ and $\frac{j}{n}$ is near $y$, then this chance is near $\frac{x}{y}$. So we expect the limit
$$ W(x, y) = \frac{\min(x, y)}{\max(x, y)} , $$ {#eq:glim-growing}
with $W(0, 0) = 0$. @exr:glim-growing proves this, for the distance of the next section. Here are two densities and the degree function of $W$. For the edge we use the symmetry and take $x < y$:
$$ t(K_2, W) = 2 \int_0^1 \int_0^y \frac{x}{y} \, dx \, dy = 2 \int_0^1 \frac{y}{2} \, dy = \frac{1}{2} . $$
For the triangle there are 6 orders of the three points, and for $x < y < z$ the product is $\frac{x}{y} \cdot \frac{x}{z} \cdot \frac{y}{z} = \frac{x^2}{z^2}$. So
$$ t(K_3, W) = 6 \int_0^1 \frac{1}{z^2} \int_0^z \int_0^y x^2 \, dx \, dy \, dz = 6 \int_0^1 \frac{1}{z^2} \cdot \frac{z^4}{12} \, dz = \frac{1}{6} . $$
The degree is $d_W(x) = \int_0^x \frac{y}{x} \, dy + \int_x^1 \frac{x}{y} \, dy = \frac{x}{2} + x \log \frac{1}{x}$. The last vertices have degree $\frac{1}{2}$, and the largest degree is $e^{-1/2} \approx 0.607$, at $x = e^{-1/2}$.
:::

These examples give the numbers of @eq:glim-three-triangles, if we accept that the densities converge when the graphs approach a graphon. The next section proves this.

::: pitfall pit:glim-homs-and-copies (Maps are not copies)
$t(H, G)$ counts maps, and different vertices of $H$ may go to the same vertex of $G$. The number of maps that are not injective is at most $\binom{v(H)}{2} n^{v(H) - 1}$. So for a sequence of graphs with $n \to \infty$ the difference disappears in the limit. For a fixed graph it matters. The 4-cycle has density $\frac{2}{16} = \frac{1}{8}$ in $K_2$, although $K_2$ contains no 4-cycle.
:::

::: check chk:glim-graphons
1. Find $t(K_3, G)$ and $t(P, G)$ for the graph $G$ of @fig:glim-graphon, where $P$ is the path with two edges.
2. Let $W(x, y) = xy$. Which graph has the larger density in $W$: the 4-cycle, or the star with four edges?
3. Replace each vertex of $G$ by $m$ vertices that are not adjacent to each other, and each edge by all $m^2$ edges between the two groups. Show that all densities stay the same.
:::
