---
title: The cut distance
---

## A norm that sees only blocks

The $L^1$ norm compares two functions point by point. We need a norm that compares them on large blocks and does not see the noise of single cells.

::: definition def:glim-cut-norm (Cut norm)
The **cut norm** of a bounded symmetric function $U$ is
$$ \lVert U \rVert_\square = \sup_{S, T \subseteq [0, 1]} \Big\lvert \int_{S \times T} U(x, y) \, dx \, dy \Big\rvert , $$ {#eq:glim-cut-norm}
where $S$ and $T$ run over all Borel sets.
:::

The sets $S$ and $T$ may overlap, and they may be equal. We have $\lVert U + V \rVert_\square \le \lVert U \rVert_\square + \lVert V \rVert_\square$ and $\lVert cU \rVert_\square = \lvert c \rvert \lVert U \rVert_\square$ for real $c$, because both hold for each pair of sets. Also $\lVert U \rVert_\square \le \lVert U \rVert_1$. If $\lVert U \rVert_\square = 0$, then $U = 0$ almost everywhere. For the proof let $s$ be a sum of finitely many functions $c_i \mathbf{1}_{S_i \times T_i}$ with $\lVert U - s \rVert_1 \le \eta$ (@thm:lsp-dense). Then $\int U s = 0$, and $\int U^2 = \int U (U - s) \le \eta \sup \lvert U \rvert$ for each $\eta > 0$.

The next lemma replaces the sets by functions, and for step functions it makes the supremum a finite maximum.

::: lemma lem:glim-cut-functions (Sets and functions)
Let $U$ be a bounded symmetric function.

1. For all Borel functions $f, g \colon [0, 1] \to [0, 1]$ we have $\displaystyle \Big\lvert \int_{[0, 1]^2} f(x) \, U(x, y) \, g(y) \, dx \, dy \Big\rvert \le \lVert U \rVert_\square$.
2. Let $U$ be a step function with the blocks $J_i \times J_j$ and the values $u_{ij}$, where $J_i$ has the length $\alpha_i$ and $1 \le i, j \le k$. Then
$$ \lVert U \rVert_\square = \max_{I, J \subseteq \{1, \dots, k\}} \Big\lvert \sum_{i \in I} \sum_{j \in J} \alpha_i \alpha_j u_{ij} \Big\rvert . $$ {#eq:glim-cut-steps}
:::

::: proof
Plan: the integral is linear in $f$, so its largest value occurs when $f$ takes only the values 0 and 1.

*Part 1.* Fix $g$, and let $h(x) = \int_0^1 U(x, y) g(y) \, dy$. The integral is $\int_0^1 f h \, dx$ by @thm:fub-fubini. For $0 \le f \le 1$ it lies between $\int_{\{h < 0\}} h$ and $\int_{\{h > 0\}} h$. So there is a set $S$ such that the function $\mathbf{1}_S$ in place of $f$ gives a value that is at least as large in absolute value. In the same way we replace $g$ by $\mathbf{1}_T$.

*Part 2.* Let $f_i$ and $g_j$ be the means of $f$ on $J_i$ and of $g$ on $J_j$, for the intervals of positive length. The integral of part 1 is $\sum_{i, j} \alpha_i \alpha_j u_{ij} f_i g_j$. For fixed $g_j$ this is a linear function of each $f_i \in [0, 1]$, so its largest and its smallest value occur for $f_i \in \{0, 1\}$. The same holds for the $g_j$. Such values belong to $f = \mathbf{1}_S$ and $g = \mathbf{1}_T$, where $S$ and $T$ are unions of intervals $J_i$.
:::

If $f$ and $g$ take values in $[-1, 1]$, the bound of part 1 must be multiplied by 4 (@exr:glim-cut-functions).

::: example ex:glim-sixteen (Sixteen pairs of sets)
Let $W_1$ be the step function with two blocks of length $\frac{1}{2}$ and the values below, and let $W_2 = \frac{1}{2}$. Then $U = W_1 - W_2$ is again a step function:
$$ W_1 \colon \begin{pmatrix} 0.8 & 0.1 \\ 0.1 & 0.7 \end{pmatrix} , \qquad U \colon \begin{pmatrix} 0.3 & -0.4 \\ -0.4 & 0.2 \end{pmatrix} . $$
By @eq:glim-cut-steps we test the sets $I, J \in \{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$. This gives 16 pairs, and the 7 pairs with an empty set give 0. The sums of the values $u_{ij}$ for the other pairs are in the table.

| $I$ and $J$ | $J = \{1\}$ | $J = \{2\}$ | $J = \{1, 2\}$ |
| --- | --- | --- | --- |
| $I = \{1\}$ | $0.3$ | $-0.4$ | $-0.1$ |
| $I = \{2\}$ | $-0.4$ | $0.2$ | $-0.2$ |
| $I = \{1, 2\}$ | $-0.1$ | $-0.2$ | $-0.3$ |

Each block has the area $\frac{1}{4}$, so $\lVert U \rVert_\square = \frac{0.4}{4} = 0.1$. The largest absolute value of a sum belongs to one block and not to the whole square. For comparison, $\lVert U \rVert_1 = \frac{1.3}{4} = 0.325$, and the edge densities differ by $\frac{0.3}{4} = 0.075$.
:::

@fig:glim-cut-norm shows a larger case, where the best set $T$ is not an interval.

::: figure fig:glim-cut-norm {fig=d7-glim-cut-norm width=1}
The cut norm of a difference. (a), (b) Two step functions $W_1$ and $W_2$ with six blocks of length $\frac{1}{6}$. (c) The difference $U = W_1 - W_2$, red for positive values and blue for negative ones, and a pair of sets $S$ (rows) and $T$ (columns) with the largest integral in absolute value, found from all $64 \cdot 64$ pairs. The cells of $S \times T$ have a dark frame.
:::

For graphs the cut norm is a number that we know from Chapter 4. Let $G$ be a graph on the vertices $1, \dots, n$ and $0 \le p \le 1$. By @eq:glim-cut-steps
$$ \lVert W_G - p \rVert_\square = \frac{1}{n^2} \max_{X, Y \subseteq V(G)} \big\lvert e(X, Y) - p \, \lvert X \rvert \, \lvert Y \rvert \big\rvert , $$ {#eq:glim-discrepancy}
where $e(X, Y)$ is the number of pairs $(x, y)$ with $x \in X$ and $y \in Y$ that are edges. So a sequence of graphs is quasirandom with the density $p$ in the sense of @def:szrl-quasirandom if and only if $\lVert W_{G_n} - p \rVert_\square \to 0$.

::: pitfall pit:glim-small-cut-norm (Small in the cut norm, large in L1)
Let $G$ be a random graph on $n$ vertices with $p = \frac{1}{2}$. Then $\lVert W_G - \frac{1}{2} \rVert_\square$ is small with high probability (@ex:szrl-random-graph), but $\lVert W_G - \frac{1}{2} \rVert_1 = \frac{1}{2}$ for every graph $G$. Many arguments with $L^1$ fail for the cut norm. For example, $U_n \to 0$ in the cut norm does not give $U_n^2 \to 0$.
:::

## Another order of the points

The names of the vertices do not matter for a graph. For graphons the renaming is a map of $[0, 1]$ to itself that keeps the measure.

A Borel map $\varphi \colon [0, 1] \to [0, 1]$ is *measure preserving* if $\lvert \varphi^{-1}(S) \rvert = \lvert S \rvert$ for each Borel set $S \subseteq [0, 1]$. A *rearrangement* is a measure preserving map $\varphi$ for which there is a Borel map $\psi \colon [0, 1] \to [0, 1]$ with $\psi(\varphi(x)) = x$ for almost every $x$. For a bounded symmetric function $U$ let
$$ U^\varphi(x, y) = U(\varphi(x), \varphi(y)) . $$ {#eq:glim-rearranged}

For example, a permutation $\sigma$ of $1, \dots, n$ gives a rearrangement that shifts each interval $I_i$ onto $I_{\sigma(i)}$. If $G'$ comes from $G$ by a new order of the vertices, then $W_{G'}$ is $W_G^\varphi$ for such a $\varphi$. The map $x \mapsto 2x \bmod 1$ preserves the measure, but it is no rearrangement, since it takes two points to the same place.

::: lemma lem:glim-rearrange (Rules for rearrangements)
Let $\varphi$ be a rearrangement, and let $\psi$ be as in the definition.

1. $\psi$ is a rearrangement too, and $\varphi(\psi(y)) = y$ for almost every $y$. If $\varphi_1$ and $\varphi_2$ are rearrangements, then $\varphi_1 \circ \varphi_2$ is one.
2. For each bounded symmetric function $U$ and each graph $H$ we have $\lVert U^\varphi \rVert_\square = \lVert U \rVert_\square$, $\lVert U^\varphi \rVert_1 = \lVert U \rVert_1$ and $t(H, U^\varphi) = t(H, U)$.
3. Let $S_1, \dots, S_k$ be a partition of $[0, 1]$ into Borel sets. There is a rearrangement $\varphi$ such that $\varphi$ maps $S_1, \dots, S_k$, up to null sets, onto intervals that follow each other from the left to the right.
:::

::: proof
*Part 1.* Let $S$ be a Borel set. The sets $\psi^{-1}(S)$ and $\varphi^{-1}(\psi^{-1}(S))$ have the same measure, and the second set is $S$ up to a null set. So $\psi$ is measure preserving. Let $E$ be the set of the $y$ with $\varphi(\psi(y)) \ne y$. The set $\varphi^{-1}(E)$ consists of the $x$ with $\varphi(\psi(\varphi(x))) \ne \varphi(x)$. It is a null set, so $\lvert E \rvert = 0$. For the composition, let $\psi_1$ and $\psi_2$ belong to $\varphi_1$ and $\varphi_2$, and take $\psi_2 \circ \psi_1$. We have $\psi_1(\varphi_1(z)) = z$ for all $z$ outside a null set $N$, and $\varphi_2^{-1}(N)$ is a null set.

*Part 2.* If $x_1, \dots, x_h$ are independent random points with the uniform distribution on $[0, 1]$, then so are $\varphi(x_1), \dots, \varphi(x_h)$. So $\int F(\varphi(x_1), \dots, \varphi(x_h)) \, dx = \int F(x_1, \dots, x_h) \, dx$ for each bounded Borel function $F$. This gives the claims on $t(H, U)$ and on the $L^1$ norm. For the cut norm let $S$ and $T$ be Borel sets and $S' = \psi^{-1}(S)$, $T' = \psi^{-1}(T)$. Then $\mathbf{1}_S(x) = \mathbf{1}_{S'}(\varphi(x))$ for almost every $x$, and the same holds for $T$. So
$$ \int_{S \times T} U^\varphi = \int \mathbf{1}_{S'}(\varphi(x)) \, U(\varphi(x), \varphi(y)) \, \mathbf{1}_{T'}(\varphi(y)) \, dx \, dy = \int_{S' \times T'} U . $$
This gives $\lVert U^\varphi \rVert_\square \le \lVert U \rVert_\square$. The other inequality is the same statement for $U^\varphi$ and $\psi$, because $(U^\varphi)^\psi = U$ almost everywhere.

*Part 3.* Let $c_i = \lvert S_1 \rvert + \dots + \lvert S_{i-1} \rvert$ and $F_i(x) = \lvert S_i \cap [0, x] \rvert$. For $x \in S_i$ let $\varphi(x) = c_i + F_i(x)$. The function $F_i$ is continuous and does not decrease. For $0 \le s \le \lvert S_i \rvert$ let $z$ be the largest point with $F_i(z) = s$. The set of the $x \in S_i$ with $\varphi(x) \le c_i + s$ is $S_i \cap [0, z]$, and it has the measure $s$. So $\varphi$ transports the Lebesgue measure on $S_i$ to the Lebesgue measure on $[c_i, c_i + \lvert S_i \rvert]$, and $\varphi$ is measure preserving. For $c_i \le y < c_i + \lvert S_i \rvert$ let $\psi(y)$ be the smallest $x$ with $F_i(x) = y - c_i$, and let $\psi(1) = 1$. On each of these intervals $\psi$ is increasing, so $\psi$ is a Borel function. If $x \in S_i$ and $\psi(\varphi(x)) \ne x$, then either $\varphi(x) = c_i + \lvert S_i \rvert$, or $F_i$ is constant on an interval $[x', x]$ with $x' < x$. In both cases $x$ lies in the union of the countably many maximal intervals on which $F_i$ is constant, or $x$ is the smallest point with $F_i(x) = \lvert S_i \rvert$. Each of these intervals meets $S_i$ in a null set.
:::

::: definition def:glim-cut-distance (Cut distance)
The **cut distance** of two graphons $U$ and $W$ is
$$ \delta_\square(U, W) = \inf_\varphi \lVert U - W^\varphi \rVert_\square , $$ {#eq:glim-cut-distance}
where $\varphi$ runs over all rearrangements of $[0, 1]$. For graphs $G$ and $G'$ with at least one vertex we write $\delta_\square(G, W) = \delta_\square(W_G, W)$ and $\delta_\square(G, G') = \delta_\square(W_G, W_{G'})$.
:::

The two graphs may have different numbers of vertices, and the names of their vertices do not matter. Let $\varphi$ be a rearrangement. By part 1 of @lem:glim-rearrange, $\varphi \circ \chi$ runs over all rearrangements, up to null sets, when $\chi$ does. So $\delta_\square(U, W^\varphi) = \delta_\square(U, W)$.

::: proposition prop:glim-pseudometric (The rules of a distance)
For graphons $U$, $V$ and $W$ we have $\delta_\square(U, W) = \delta_\square(W, U)$ and $\delta_\square(U, W) \le \delta_\square(U, V) + \delta_\square(V, W)$. Moreover $\delta_\square(U, W) \le \lVert U - W \rVert_\square \le \lVert U - W \rVert_1$.
:::

::: proof
Let $\varphi$ be a rearrangement and $\psi$ as in the definition. Then $\lVert U - W^\varphi \rVert_\square = \lVert (U - W^\varphi)^\psi \rVert_\square = \lVert U^\psi - W \rVert_\square$. This gives the symmetry. Now let $\lVert U - V^\varphi \rVert_\square \le \delta_\square(U, V) + \eta$ and $\lVert V - W^\chi \rVert_\square \le \delta_\square(V, W) + \eta$. The map $\chi \circ \varphi$ is a rearrangement, and
$$ \lVert U - W^{\chi \circ \varphi} \rVert_\square \le \lVert U - V^\varphi \rVert_\square + \lVert (V - W^\chi)^\varphi \rVert_\square \le \delta_\square(U, V) + \delta_\square(V, W) + 2 \eta . $$
This holds for each $\eta > 0$. The last claim uses the map $\varphi(x) = x$.
:::

Different graphons can have the cut distance 0, and the infimum in @eq:glim-cut-distance need not be a minimum (@exr:glim-distance-zero). We say that $U$ and $W$ are *equivalent* if $\delta_\square(U, W) = 0$. By @prop:glim-pseudometric this is an equivalence relation, and $\delta_\square$ is a [[metric-space|metric]] on the set of the classes.

::: remark rem:glim-other-forms (Other forms of the distance)
Some books take the infimum of $\lVert U^\varphi - W^\chi \rVert_\square$ over all pairs of measure preserving maps $\varphi$ and $\chi$, for example over $x \mapsto 2x \bmod 1$ too. This gives the same number [@lovasz2012, Section 8.2]. We do not use this fact.
:::

## The counting lemma

Now we connect the two answers of @sec:glim-opening. If two graphons are near each other in the cut distance, then all densities are near each other.

::: theorem thm:glim-counting (Counting lemma for graphons)
Let $H$ be a graph, and let $U$ and $W$ be graphons. Then
$$ \lvert t(H, U) - t(H, W) \rvert \le e(H) \, \delta_\square(U, W) . $$ {#eq:glim-counting}
:::

::: proof
Plan: change $U$ into $W$ on one edge of $H$ after the other. In each step only one factor of the integrand changes, and the rest is a product of a function of $x_a$ and a function of $x_b$.

By @lem:glim-rearrange $t(H, W^\varphi) = t(H, W)$ for each rearrangement $\varphi$. So it is enough to show the bound $e(H) \lVert U - W \rVert_\square$. Let $e_1, \dots, e_m$ be the edges of $H$. Let $t_j$ be the integral with the factor $W$ for the edges $e_1, \dots, e_j$ and with the factor $U$ for the other edges. Then $t_0 = t(H, U)$ and $t_m = t(H, W)$. We show that $\lvert t_{j-1} - t_j \rvert \le \lVert U - W \rVert_\square$.

Let $e_j = ab$. The integrand of $t_{j-1} - t_j$ is $U(x_a, x_b) - W(x_a, x_b)$ times the factors of the other $m - 1$ edges. Fix the variables of all vertices other than $a$ and $b$. Since $H$ has no multiple edges, no other factor contains both $x_a$ and $x_b$. So the product of the other factors is $f(x_a) \, g(x_b)$, where $f$ and $g$ have values in $[0, 1]$. By part 1 of @lem:glim-cut-functions
$$ \Big\lvert \int f(x_a) \big( U(x_a, x_b) - W(x_a, x_b) \big) g(x_b) \, dx_a \, dx_b \Big\rvert \le \lVert U - W \rVert_\square . $$
The integral over the other variables, by @thm:fub-fubini, gives the claim.
:::

The values in $[0, 1]$ are needed for $f$ and $g$. For $H = K_2$ the bound says that the edge densities differ by at most the cut distance. In @ex:glim-sixteen this is $0.075 \le 0.1$. With @ex:glim-half-graph we now know that $\lvert t(H, F_n) - t(H, W) \rvert \le \frac{e(H)}{n}$ for the folded half graphs and their limit. For the triangle this means $t(K_3, F_n) \to \frac{1}{4}$.

::: check chk:glim-cut-distance
1. Find the cut norm of the step function with two blocks of length $\frac{1}{2}$ and the values $u_{11} = u_{22} = 1$, $u_{12} = u_{21} = -1$.
2. Let $G$ be a graph with 100 vertices and $\delta_\square(G, \frac{1}{2}) \le 0.01$. Which bounds do you get for the edge density and for the density of the triangle in $G$?
3. Let $G$ and $G'$ be graphs with the same vertices $1, \dots, n$, and let $G'$ have $m$ edges more than $G$, and all edges of $G$. Show that $\lVert W_{G'} - W_G \rVert_\square = \frac{2m}{n^2}$.
:::
