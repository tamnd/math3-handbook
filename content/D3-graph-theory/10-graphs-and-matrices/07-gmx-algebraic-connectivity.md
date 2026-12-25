---
title: Algebraic connectivity
---

The Laplacian eigenvalue $\mu_1$ is always 0, and $\mu_2 > 0$ exactly when $G$ is connected. M. Fiedler saw that the size of $\mu_2$ measures how well $G$ is connected [@fiedler1973]. Its eigenvector finds a good place to cut the graph in two.

## The second Laplacian eigenvalue

::: definition def:gmx-algebraic-connectivity (Algebraic connectivity)
The **algebraic connectivity** of a graph $G$ is its second smallest Laplacian eigenvalue $\mu_2$. A **Fiedler vector** of $G$ is an eigenvector of $L$ for $\mu_2$.
:::

::: lean def:gmx-algebraic-connectivity
:::

By @thm:laplacian-components, the multiplicity of the eigenvalue 0 of $L$ is the number of components of $G$. So $\mu_2 > 0$ if and only if $G$ is connected. The vector $\mathbf{1}$ is an eigenvector for $\mu_1 = 0$, so we may take $\mathbf{1}/\sqrt n$ as the first vector of an orthonormal basis of eigenvectors of $L$. The others span the space of the vectors orthogonal to $\mathbf{1}$. As in @eq:gmx-rayleigh-sum, with the order of the eigenvalues reversed, we get
$$ \mu_2 = \min \left\{ \frac{\sum_{ij \in E} (x_i - x_j)^2}{\sum_i x_i^2} : \mathbf{x} \ne \mathbf{0}, \ \sum_i x_i = 0 \right\} , $$ {#eq:gmx-fiedler-min}
and the minimum is reached exactly at the Fiedler vectors. A vector $\mathbf{x}$ orthogonal to $\mathbf{1}$ places the vertices on a line, and the quotient is small when the edges are short compared with the spread of the vertices.

Some values of $\mu_2$ follow from @prop:gmx-spectra-examples, since $\mu_i = k - \lambda_i$ for a $k$-regular graph:

- $K_n$ has $\mu_2 = n$;
- the cube $Q_d$ and the Petersen graph have $\mu_2 = 2$;
- the cycle $C_n$ has $\mu_2 = 2 - 2\cos(2\pi/n)$;
- the star $K_{1,n-1}$ has the Laplacian spectrum $0$, $1$ with multiplicity $n - 2$, and $n$, so $\mu_2 = 1$.

The path $P_n$ is not regular. Its Laplacian eigenvalues are $2 - 2\cos(\pi j/n)$ for $j = 0, \dots, n - 1$, with the eigenvectors $x_v = \cos((2v - 1)\pi j/(2n))$. To check this, put $x_0 = x_1$ and $x_{n+1} = x_n$; then the equation at an end becomes the equation at an inner vertex. So $\mu_2(P_n) = 2 - 2\cos(\pi/n)$, which is about $\pi^2/n^2$.

## Algebraic connectivity and vertex connectivity

::: theorem thm:gmx-fiedler (Fiedler's bound) {lean="none: needs the algebraic connectivity and the vertex connectivity; the proof is long"}
If $G$ is not a complete graph, then $\mu_2 \le \kappa(G)$.
:::

::: proof
Let $S$ be a separating set with $\kappa(G)$ vertices, and split $V - S$ into two nonempty sets $X$ and $Y$ with no edge between them. Let $\mathbf{x}$ be $|Y|$ on $X$, $-|X|$ on $Y$ and 0 on $S$. Then $\sum_i x_i = |X||Y| - |Y||X| = 0$. In @eq:gmx-fiedler-min, only the edges from $X$ to $S$ and from $Y$ to $S$ add to the numerator. There are at most $|X||S|$ and $|Y||S|$ of them, so
$$ \sum_{ij \in E} (x_i - x_j)^2 \le |S| \big( |X||Y|^2 + |Y||X|^2 \big) = |S| \sum_i x_i^2 . $$
:::

With Whitney's inequality (@thm:kcon-whitney-inequality), every graph that is not complete has $\mu_2 \le \kappa \le \kappa' \le \delta$. The star has $\mu_2 = \kappa = 1$, so the bound is exact. The cycle $C_n$ has $\kappa = 2$ and $\mu_2 \to 0$, so $\mu_2$ can be much smaller than $\kappa$.

## Cutting a graph in two

For a set $X$ of vertices, let $e(X, \bar X)$ be the number of edges from $X$ to its complement. The isoperimetric number is
$$ h(G) = \min \left\{ \frac{e(X, \bar X)}{|X|} : 0 < |X| \le n/2 \right\} . $$
A small $h(G)$ means a small cut that splits off a large part, a bottleneck. The [discrete Cheeger inequality]{.idx} compares $h(G)$ with $\mu_2$.

::: theorem thm:gmx-cheeger (The discrete Cheeger inequality) {lean="none: the discrete Cheeger inequality is not in Mathlib; the proof is long"}
For every graph $G$, $\mu_2 \le 2h(G)$. If $G$ is $k$-regular, then $h(G) \le \sqrt{2k\mu_2}$.
:::

We prove only the first half. Let $X$ reach the minimum, with $s = |X|$, and let $\mathbf{x} = \mathbf{1}_X - \frac{s}{n}\mathbf{1}$. Then $\sum_i x_i = 0$, and $x_i - x_j$ is $\pm 1$ on the edges from $X$ to $\bar X$ and 0 on the others. So @eq:gmx-fiedler-min gives
$$ \mu_2 \le \frac{e(X, \bar X)}{s(n - s)/n} \le \frac{2\,e(X, \bar X)}{s} = 2h(G) , $$
since $n - s \ge n/2$. The second half is harder; we state it without proof, and D22 returns to it [@alon1986]. Together they say that a graph has no bottleneck if and only if $\mu_2$ is not small. Graphs with a bounded degree and $\mu_2$ bounded away from 0 are [expanders]{.idx}.

The proof of the second half also gives a method. Sort the vertices by their entries in a Fiedler vector, and take for $X$ the best of the $n - 1$ sets of the first $j$ vertices. This is spectral partitioning. @fig:gmx-fiedler shows it on a graph with two clusters.

::: figure fig:gmx-fiedler {fig=d3-gmx-fiedler width=0.85}
Left: a graph with two clusters of seven vertices, joined by two edges. The vertices are colored by the sign of their entry in the Fiedler vector. Right: the entries of the Fiedler vector, sorted. The sign change, a large jump in the sorted entries, cuts the two edges between the clusters.
:::

::: check chk:gmx-algebraic-connectivity
1. Compute $\mu_2$ of $K_{1,3}$ from its Laplacian spectrum, and compare it with $\kappa$.
2. For the path $P_n$ with $n$ even, find a set $X$ that shows $h(P_n) \le 2/n$. Compare this with $\mu_2(P_n)$ and the first half of @thm:gmx-cheeger.
3. Why does @thm:gmx-fiedler fail for $K_n$?
:::
