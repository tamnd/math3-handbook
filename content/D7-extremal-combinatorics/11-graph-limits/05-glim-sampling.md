---
title: Samples and convergence
---

## Random graphs from a graphon

We have passed from graphs to graphons. The way back is a random choice.

::: definition def:glim-random-graph (W-random graph)
Let $W$ be a graphon. Choose independent points $x_1, x_2, \dots$ with the uniform distribution on $[0, 1]$. Given these points, join each pair $i < j$ with the probability $W(x_i, x_j)$, all choices independent. The graph on the vertices $1, \dots, n$ is the **W-random graph** $\mathbb{G}(n, W)$.
:::

For the constant $W = p$ this is the [[binomial-random-graph|binomial random graph]] $G(n, p)$. The graphs $\mathbb{G}(1, W), \mathbb{G}(2, W), \dots$ grow by one vertex in each step, so they are defined on one probability space, and we can speak of almost sure convergence. We can take uniform variables $z_{ij}$ on $[0, 1)$, independent of each other and of the points, and make $ij$ an edge if $z_{ij} < W(x_i, x_j)$. Countably many independent uniform variables exist by @prop:fub-independent-sequences. @fig:glim-samples shows samples from $W(x, y) = xy$.

::: figure fig:glim-samples {fig=d7-glim-samples width=1}
Samples from the graphon $W(x, y) = xy$ with 20, 80 and 320 points, and $W$ itself. In each sample the vertices are in the order of their points $x_i$. The picture for 320 points is drawn with 40 rows, and the gray of a cell is the share of the edges among 64 entries of the matrix.
:::

The expected values are right from the start. Let $F$ be a graph with the vertices $1, \dots, n$. For fixed points the probability that all edges of $F$ are present is $\prod_{ij \in E(F)} W(x_i, x_j)$. So
$$ \mathbb{P}\big( F \subseteq \mathbb{G}(n, W) \big) = t(F, W) . $$ {#eq:glim-sample-density}

## Samples converge

::: lemma lem:glim-pair-average (Averages over pairs)
Let $h \colon [0, 1]^2 \to [0, 1]$ be a symmetric Borel function, and let $x_1, x_2, \dots$ be independent uniform points. Then almost surely $\displaystyle A_n = \frac{1}{n^2} \sum_{1 \le i, j \le n, \, i \ne j} h(x_i, x_j) \to \int_{[0, 1]^2} h$.
:::

::: proof
Let $I = \int h$. Then $\mathbb{E}[A_n] = (1 - \frac{1}{n}) I$. Two terms $h(x_i, x_j)$ and $h(x_k, x_l)$ are independent if the pairs have no common index. At most $4 n^3$ pairs of terms have one, and each covariance is at most 1. So $\operatorname{Var}(A_n) \le \frac{4}{n}$. By Chebyshev's inequality (@thm:chebyshev-inequality) $\mathbb{P}(\lvert A_{m^2} - \mathbb{E}[A_{m^2}] \rvert \ge \eta) \le \frac{4}{\eta^2 m^2}$. The sum over $m$ is finite, so by @thm:borel-cantelli-first $A_{m^2} \to I$ almost surely. The sum $n^2 A_n$ does not decrease with $n$. For $m^2 \le n \le (m+1)^2$ this gives
$$ \frac{m^4}{(m+1)^4} A_{m^2} \le A_n \le \frac{(m+1)^4}{m^4} A_{(m+1)^2} , $$
and both sides tend to $I$.
:::

::: theorem thm:glim-sampling (Samples converge)
Let $W$ be a graphon. Then almost surely $\delta_\square(\mathbb{G}(n, W), W) \to 0$ for $n \to \infty$.
:::

::: proof
Plan: first replace the random edges by the numbers $W(x_i, x_j)$, with a tail bound for all pairs of sets. Then replace $W$ by a step function and use the same points for both. For a step function the matrix of the values is a step function with almost the same blocks.

For a graphon $V$ let $M_n^V$ be the step function on the blocks $I_i \times I_j$ of length $\frac{1}{n}$ with the value $V(x_i, x_j)$ for $i \ne j$ and 0 for $i = j$. Let $G_n = \mathbb{G}(n, W)$.

*(a) From edges to values.* We show that almost surely $\lVert W_{G_n} - M_n^W \rVert_\square \to 0$. Fix the points $x_i$. For $X, Y \subseteq \{1, \dots, n\}$ let $Z_{X,Y}$ be the sum over $i \in X$ and $j \in Y$ of the differences of the two matrices. Each pair $i < j$ occurs in this sum 0, 1 or 2 times. So $Z_{X,Y}$ is a sum of at most $\frac{n^2}{2}$ independent terms with mean 0, and each term lies in an interval of length at most 2. By @thm:hoeffding, for $\eta > 0$,
$$ \mathbb{P}\big( \lvert Z_{X,Y} \rvert \ge \eta n^2 \big) \le 2 \exp \Big( - \frac{2 \eta^2 n^4}{4 \cdot n^2 / 2} \Big) = 2 e^{-\eta^2 n^2} . $$ {#eq:glim-sample-tail}
There are $4^n$ pairs $(X, Y)$. By @eq:glim-cut-steps the probability that $\lVert W_{G_n} - M_n^W \rVert_\square \ge \eta$ is at most $2 \cdot 4^n e^{-\eta^2 n^2}$. This holds for all choices of the points, so it holds without the condition. The sum over $n$ is finite, and @thm:borel-cantelli-first gives the claim, with $\eta = 1, \frac{1}{2}, \frac{1}{3}, \dots$

*(b) Step functions.* Let $V$ be a graphon that is a step function for the intervals $J_1, \dots, J_k$. We show that almost surely $\delta_\square(M_n^V, V) \to 0$. The class of $M_n^V$ does not change if we sort the vertices by the interval that contains their point. After that, $M_n^V$ has the values of $V$ on blocks $J_i' \times J_j'$, except on the diagonal cells, which have the total area $\frac{1}{n}$. Here $J_1', \dots, J_k'$ are consecutive intervals, and the length of $J_i'$ is the share of the points $x_1, \dots, x_n$ in $J_i$. Let $b_i$ and $b_i'$ be the right ends of $J_i$ and $J_i'$. A point $x$ that lies in $J_i$ and in $J_{i'}'$ with $i \ne i'$ lies between $b_l$ and $b_l'$ for some $l < k$. So
$$ \delta_\square(M_n^V, V) \le \frac{1}{n} + 2 \sum_{l=1}^{k-1} \lvert b_l - b_l' \rvert . $$
By @thm:strong-law the share $b_l'$ of the points to the left of $b_l$ tends to $b_l$ almost surely.

*(c) All graphons.* Let $\varepsilon > 0$. There is a graphon $V$ that is a step function with $\lVert W - V \rVert_1 \le \varepsilon$. To see this, take a sum $s$ of finitely many functions $c_i \mathbf{1}_{B_i}$ with rectangles $B_i$ and $\lVert W - s \rVert_1 \le \varepsilon$ (@thm:lsp-dense). Replace $s(x, y)$ by $\frac{1}{2} (s(x, y) + s(y, x))$, and then values below 0 by 0 and values above 1 by 1. None of this increases the distance to $W$. The sides of the rectangles cut $[0, 1]$ into finitely many intervals.

With the same points for $W$ and $V$ we have
$$ \lVert M_n^W - M_n^V \rVert_1 = \frac{1}{n^2} \sum_{i \ne j} \lvert W(x_i, x_j) - V(x_i, x_j) \rvert . $$
By @lem:glim-pair-average this tends almost surely to $\lVert W - V \rVert_1 \le \varepsilon$. The triangle inequality gives
$$ \delta_\square(G_n, W) \le \lVert W_{G_n} - M_n^W \rVert_\square + \lVert M_n^W - M_n^V \rVert_1 + \delta_\square(M_n^V, V) + \lVert V - W \rVert_1 , $$
and so almost surely $\limsup_n \delta_\square(G_n, W) \le 2 \varepsilon$. We use this for $\varepsilon = 1, \frac{1}{2}, \frac{1}{3}, \dots$ and get the theorem.
:::

So each graphon is the limit of a sequence of graphs. Almost sure convergence implies $\mathbb{P}(\delta_\square(\mathbb{G}(n, W), W) > \varepsilon) \to 0$ for each $\varepsilon > 0$, and this weaker form is often enough. It is all that the next proof needs.

## Two kinds of convergence are one

::: theorem thm:glim-equivalence (Densities and the cut distance)
1. Let $U$ and $W$ be graphons with $t(H, U) = t(H, W)$ for every graph $H$. Then $\delta_\square(U, W) = 0$.
2. For graphons $W_1, W_2, \dots$ these statements are equivalent:

(a) for every graph $H$ the numbers $t(H, W_n)$ converge;

(b) there is a graphon $W$ with $\delta_\square(W_n, W) \to 0$.

If they hold, then $t(H, W_n) \to t(H, W)$ for every graph $H$, and $W$ is unique up to equivalence.
:::

::: proof
*Part 1.* Let $F$ be a graph on the vertices $1, \dots, n$. The probability of $\mathbb{G}(n, W) = F$ is the integral of the product of $W(x_i, x_j)$ over the edges and $1 - W(x_i, x_j)$ over the other pairs. If we multiply out, we get a sum of terms $\pm t(F', W)$ with graphs $F' \supseteq F$ on the same vertices. So $\mathbb{G}(n, U)$ and $\mathbb{G}(n, W)$ have the same distribution. Let $\varepsilon > 0$. By @thm:glim-sampling there is an $n$ with
$$ \mathbb{P}\big( \delta_\square(\mathbb{G}(n, U), U) > \varepsilon \big) < \frac{1}{2} \quad \text{and} \quad \mathbb{P}\big( \delta_\square(\mathbb{G}(n, W), W) > \varepsilon \big) < \frac{1}{2} . $$
In the first bound we may replace $\mathbb{G}(n, U)$ by $\mathbb{G}(n, W)$. So there is a graph $F$ with $\delta_\square(F, U) \le \varepsilon$ and $\delta_\square(F, W) \le \varepsilon$. This gives $\delta_\square(U, W) \le 2 \varepsilon$ for each $\varepsilon > 0$.

*Part 2.* (b) implies (a) and $t(H, W_n) \to t(H, W)$ by @thm:glim-counting. If (b) holds for $W$ and for $W'$, then $\delta_\square(W, W') = 0$ by the triangle inequality.

Now let (a) hold. By @thm:glim-compactness a subsequence converges to a graphon $W$. By @thm:glim-counting the densities $t(H, W)$ are the limits of the numbers $t(H, W_n)$. Suppose that $\delta_\square(W_n, W)$ does not tend to 0. Then there are an $\varepsilon > 0$ and a subsequence with $\delta_\square(W_n, W) \ge \varepsilon$ for all its members. By compactness a part of this subsequence converges to a graphon $W'$ with $\delta_\square(W', W) \ge \varepsilon$. But $W'$ has the same densities as $W$, which contradicts part 1.
:::

A sequence of graphs $G_n$ is called *convergent* if the numbers $t(H, G_n)$ converge for every graph $H$. By the theorem, with $W_n = W_{G_n}$, it then has a limit graphon, and by compactness every sequence of graphs has a convergent subsequence. We can choose freely which of the two sides we use. Densities are easy to compute, and the cut distance is good for estimates with sets.

@fig:glim-triangle shows this for two numbers. The map $W \mapsto (t(K_2, W), t(K_3, W))$ is continuous on a compact space, so its image is a closed set in the plane. The points of graphs approach the point of their limit.

::: figure fig:glim-triangle {fig=d7-glim-triangle width=1}
Edge density and triangle density. (a) The small gray dots are the points $(t(K_2, G), t(K_3, G))$ of all graphs with 2 to 6 vertices. The upper curve is $t^{3/2}$, a bound for all graphons by two uses of the inequality of Cauchy and Schwarz. (b) The part in the frame of (a), around the edge density $\frac{1}{2}$, without the gray dots and the curve. The black dots belong to the three sequences of @fig:glim-opening with 10, 20, 40, 80 and 160 vertices. The red rings are the limit points $(\frac{1}{2}, \frac{1}{4})$, $(\frac{1}{2}, \frac{1}{6})$ and $(\frac{1}{2}, \frac{1}{8})$, from the top to the bottom.
:::

::: check chk:glim-sampling
1. What is the probability that $\mathbb{G}(3, W)$ is a triangle, for $W(x, y) = xy$? What is the expected number of edges of $\mathbb{G}(n, W)$?
2. Let $W$ be the graphon $W_{K_2}$. Describe the graph $\mathbb{G}(n, W)$.
3. Let $G_n$ be the disjoint union of two complete graphs with $n$ vertices each for even $n$, and the complete bipartite graph $K_{n,n}$ for odd $n$. Is the sequence convergent?
:::
