---
title: Solutions
---

## Check yourself

::: answer chk:gmx-matrices
1. $\sum \lambda_i^2 = 8 = 2m$, so $m = 4$. $\sum \lambda_i^3 = 8 - 8 = 0$, so there are no triangles.
2. $L = nI - J$. It maps $\mathbf{1}$ to $\mathbf{0}$ and each vector orthogonal to $\mathbf{1}$ to $n$ times itself. So the spectrum is $0$ once and $n$ with multiplicity $n - 1$.
3. Each edge with its two ends is $K_2$, with the eigenvalues $1$ and $-1$. The adjacency matrix is block diagonal, so the spectrum is $1, 1, -1, -1$.
:::

::: answer chk:gmx-matrix-tree
1. $\tau = (1 \cdot 1 \cdot 4)/4 = 1$.
2. If $G$ is not connected, 0 is an eigenvalue of $L$ at least twice by @thm:laplacian-components. So $\mu_2 = 0$, and the product is 0.
3. $L_5$ is the $4 \times 4$ matrix with $2$ on the diagonal and $-1$ next to it. Expanding along the first row gives the determinants $2, 3, 4, 5$ for the sizes $1, 2, 3, 4$. So $\tau(C_5) = 5$: delete any one of the five edges.
:::

::: answer chk:gmx-best
1. The arcs out of the vertices $v \ne r$ form the only arborescence, so $\tau_r = 1$, and @eq:gmx-best gives $1 \cdot (0!)^n = 1$. The cycle is the only Euler circuit.
2. The empty set is the only arborescence, and $\operatorname{ec} = 1 \cdot 1! = 1$: the two orders of the loops are rotations of each other.
3. Let $a, b$ go from 1 to 2 and $c, d$ from 2 to 1. An arborescence converging to 1 is $\{c\}$ or $\{d\}$, so $\tau_1 = 2$. Every out-degree is 2, so $\operatorname{ec} = 2$. The circuits are $a, c, b, d$ and $a, d, b, c$.
:::

::: answer chk:gmx-tutte-matrix
1. $\det T = \det T^{\mathsf T} = \det(-T) = (-1)^n \det T$. For odd $n$ this gives $\det T = -\det T$, so $\det T = 0$.
2. The only perfect matching of $P_4$ is $\{12, 34\}$. By the proof of @thm:gmx-tutte-matrix, $\det T = (x_{12}x_{34})^2$.
3. $f(3) = f(2) + f(1) = 3$. In @thm:gmx-kasteleyn with $m = 2$ and $n = 3$, the factors are $1 + 4\cos^2(\pi/4) = 3$ and $1 + 4\cos^2(\pi/2) = 1$, with the product 3.
:::

::: answer chk:gmx-eigenvalues
1. Exactly the graphs without edges: if $m > 0$, then $\lambda_1 \ge 2m/n > 0$ by @thm:gmx-degree-bounds.
2. By @thm:gmx-diameter, the diameter is at most 2. The Petersen graph and $K_{p,q}$ with $p + q \ge 3$ reach it.
3. The spectrum is not symmetric about 0: it contains $2$ but not $-2$. By @thm:gmx-bipartite-symmetric, $C_5$ is not bipartite.
:::

::: answer chk:gmx-bounds
1. The bound is $8 \cdot 3/(3 + 3) = 4$. The four words of $\{0, 1\}^3$ with an even number of ones are independent, so it is exact.
2. Wilf's bound gives $\chi \le 1 + \sqrt{pq}$, far above 2 when $p$ and $q$ are large.
3. For $K_n$, $\lambda_1 = n - 1$ and $\lambda_n = -1$. Wilf's bound gives $1 + (n - 1) = n$, and Hoffman's bound gives $1 + (n - 1) = n$. So both are exact.
:::

::: answer chk:gmx-algebraic-connectivity
1. The spectrum is $0, 1, 1, 4$, so $\mu_2 = 1$. The center separates the star, so $\kappa = 1$, and @thm:gmx-fiedler holds with equality.
2. Let $X$ be the first $n/2$ vertices. One edge leaves $X$, so $h(P_n) \le 1/(n/2) = 2/n$. The first half of @thm:gmx-cheeger says $\mu_2 \le 4/n$, while $\mu_2(P_n)$ is about $\pi^2/n^2$, much smaller.
3. $K_n$ has no separating set, and the proof needs one. In fact $\mu_2(K_n) = n > n - 1 = \kappa(K_n)$.
:::

## Exercises

::: solution exr:gmx-star-spectrum
By @prop:gmx-spectra-examples with $p = 1$ and $q = 3$, the spectrum is $\sqrt3, 0, 0, -\sqrt3$. For the Laplacian, a vector that is 0 at the center and has the sum 0 on the leaves satisfies $L\mathbf{x} = \mathbf{x}$, since each leaf has degree 1 and the center sees the sum 0. This gives the eigenvalue 1 twice. The trace of $L$ is 6, so the last eigenvalue is $6 - 0 - 1 - 1 = 4$.
:::

::: solution exr:gmx-kite-trees
Let the missing edge be $34$. The degrees are $3, 3, 2, 2$, and $L_4$ has the rows $(3, -1, -1)$, $(-1, 3, -1)$ and $(-1, -1, 2)$. Its determinant is $3 \cdot 5 - 1 \cdot 3 - 1 \cdot 4 = 8$. From the spectrum, $\tau = (2 \cdot 4 \cdot 4)/4 = 8$.
:::

::: solution exr:gmx-tutte-c4
The matrix has the rows $(0, x_{12}, 0, x_{14})$, $(-x_{12}, 0, x_{23}, 0)$, $(0, -x_{23}, 0, x_{34})$ and $(-x_{14}, 0, -x_{34}, 0)$. Its determinant is
$$ (x_{12}x_{34} + x_{14}x_{23})^2 = x_{12}^2x_{34}^2 + 2x_{12}x_{23}x_{34}x_{14} + x_{14}^2x_{23}^2 . $$
The matchings $\{12, 34\}$ and $\{14, 23\}$ give the first and the last term. The middle term comes from the two permutations that run around the cycle, one in each direction.
:::

::: solution exr:gmx-complete-bipartite-trees
Let the side $P$ have $p$ vertices of degree $q$. Let $\mathbf{x}$ be 0 on the other side $Q$, with the sum 0 on $P$. A vertex of $P$ has no neighbour in $P$, and a vertex of $Q$ sees the sum 0. So $L\mathbf{x} = q\mathbf{x}$, on a space of dimension $p - 1$. In the same way $p$ has multiplicity $q - 1$. With $\mu_1 = 0$ and the trace $2pq$, the last eigenvalue is $2pq - q(p - 1) - p(q - 1) = p + q$. By @thm:gmx-laplacian-eigenvalues-trees, $\tau = q^{p-1}p^{q-1}(p + q)/(p + q)$.
:::

::: solution exr:gmx-star-lambda
The star is $K_{1,n-1}$, so $\lambda_1 = \sqrt{n - 1}$ by @prop:gmx-spectra-examples. For a graph $G$, let $v$ have degree $\Delta$, and let $\mathbf{x}$ be $\sqrt\Delta$ at $v$, 1 at the neighbours of $v$, and 0 elsewhere. The edges at $v$ give $\mathbf{x}^{\mathsf T}A\mathbf{x} \ge 2\Delta\sqrt\Delta$, and the other edges add nonnegative terms. Since $\mathbf{x}^{\mathsf T}\mathbf{x} = 2\Delta$, @thm:rayleigh gives $\lambda_1 \ge R(\mathbf{x}) \ge \sqrt\Delta$.
:::

::: solution exr:gmx-petersen-trees
The graph is 3-regular, so $\mu_i = 3 - \lambda_i$: $0$ once, $2$ five times and $5$ four times. Then $\tau = 2^5 \cdot 5^4/10 = 2000$.
:::

::: solution exr:gmx-cube-ratio
$Q_d$ has $n = 2^d$, $k = d$ and $\lambda_n = -d$, so the bound is $2^d d/(2d) = 2^{d-1}$. The words with an even number of ones form an independent set of this size, since a neighbour differs in one place. Hoffman's bound gives $1 - d/(-d) = 2$, which is exact.
:::

::: solution exr:gmx-complement-laplacian
The complement has $A(\bar G) = J - I - A$ and $D(\bar G) = (n - 1)I - D$, so $L(\bar G) = nI - J - L$. Take an orthonormal basis of eigenvectors of $L$ with $\mathbf{q}_1 = \mathbf{1}/\sqrt n$. For $i \ge 2$, $J\mathbf{q}_i = \mathbf{0}$ and $L(\bar G)\mathbf{q}_i = (n - \mu_i)\mathbf{q}_i$, and $L(\bar G)\mathbf{1} = \mathbf{0}$. Now $K_n - e$ is the complement of one edge and $n - 2$ isolated vertices. That graph has the Laplacian spectrum $0$ with multiplicity $n - 1$, and $2$. So $K_n - e$ has $0$, $n$ with multiplicity $n - 2$, and $n - 2$, and $\tau = n^{n-2}(n - 2)/n$.
:::

::: solution exr:gmx-lagrange
$MM^{\mathsf T}$ has the rows $(\sum a_i^2, \sum a_ib_i)$ and $(\sum a_ib_i, \sum b_i^2)$, so its determinant is the left side. For $S = \{i, j\}$ with $i < j$, $\det M_S = a_ib_j - a_jb_i$ and $N^S = M_S^{\mathsf T}$. So each term of @eq:gmx-cauchy-binet is $(a_ib_j - a_jb_i)^2$. The right side is at least 0, which is the Cauchy-Schwarz inequality $(\sum a_ib_i)^2 \le \sum a_i^2 \sum b_i^2$.
:::

::: solution exr:gmx-complete-digraph-circuits
Each vertex has out-degree $n - 1$, which gives the factor $((n - 2)!)^n$. Each spanning tree of $K_n$ has exactly one direction of its edges toward $r$, so the arborescences converging to $r$ correspond to the spanning trees of $K_n$, and $\tau_r = n^{n-2}$ by Cayley's formula. So $\operatorname{ec}(K_3^{*}) = 3$ and $\operatorname{ec}(K_4^{*}) = 16 \cdot 2^4 = 256$.
:::

::: solution exr:gmx-find-matching
A yes is always right, so the current graph always has a perfect matching. Let $e$ be an edge that remains at the end. When $e$ was tested, the graph without $e$ had no perfect matching, and the final graph without $e$ is smaller, so it has none either. So every edge of the final graph lies in every perfect matching of it, and the final graph is a perfect matching. With a first test of $G$ there are $m + 1$ tests, each wrong with probability at most $n/q$, so the union bound gives about $mn/q$.
:::

::: solution exr:gmx-odd-cycle-bounds
By @prop:gmx-spectra-examples, $\lambda_1 = 2$ and $\lambda_n = 2\cos(\pi(n - 1)/n) = -2\cos(\pi/n)$. Hoffman's bound is $1 + 1/\cos(\pi/n)$, which is larger than 2, so $\chi \ge 3$, and this is exact. The ratio bound is $n\cos(\pi/n)/(1 + \cos(\pi/n))$, which is less than $n/2$. Since $n$ is odd and $\alpha$ is an integer, $\alpha \le (n - 1)/2$, which is exact.
:::

::: solution exr:gmx-three-eigenvalues
1. By @thm:gmx-diameter the diameter is at most 1, so any two vertices are adjacent.
2. Let $p(x) = (x - \theta)(x - \eta)$. Here $\lambda_1 = k$, with the eigenvector $\mathbf{1}$, and it is simple by @prop:gmx-perron-graph. So the eigenvectors orthogonal to $\mathbf{1}$ have the eigenvalues $\theta$ or $\eta$, and $p(A)$ maps them to $\mathbf{0}$. Also $p(A)\mathbf{1} = p(k)\mathbf{1}$. The matrix $\frac{p(k)}{n}J$ does the same on this basis, so the two matrices are equal. For two vertices $u \ne v$ that are not adjacent, the entry $(u, v)$ gives $(A^2)_{uv} = p(k)/n > 0$, so $u$ and $v$ have a common neighbour. The graph is not complete, since $K_n$ has two distinct eigenvalues. So its diameter is 2.
:::

::: solution exr:gmx-kirchhoff
1. Let $z$ be the merged vertex. The other vertices keep their degrees, since their edges to $u$ and $v$ become edges to $z$, and the edges among them do not change. So the Laplacian of $G_{uv}$ without the row and the column of $z$ is the Laplacian of $G$ without the rows and the columns of $u$ and $v$. By @thm:gmx-matrix-tree for multigraphs, its determinant is $\tau(G_{uv})$.
2. $\tau(C_4) = 4$, and merging two adjacent vertices gives a triangle, with $\tau = 3$. The circuit is one resistor in parallel with three in series, and $1 \cdot 3/(1 + 3) = 3/4$.
:::

::: solution exr:gmx-kasteleyn-8
A double loop over $j, k = 1, \dots, 4$ that multiplies the factors in `float64` gives a number within $10^{-6}$ of $12988816$.
:::

::: solution exr:gmx-schwartz-degrees
Induction on $m$. Write $p = \sum_{i=0}^{t} x_1^i q_i$ with $q_t \ne 0$ and $t \le d_1$. The polynomial $q_t$ has degree at most $d_i$ in $x_i$ for $i \ge 2$, so it vanishes with probability at most $\sum_{i \ge 2} d_i/|S_i|$. Otherwise $p(x_1, s_2, \dots, s_m)$ has degree $t \le d_1$ in $x_1$, and vanishes with probability at most $d_1/|S_1|$.
:::

::: solution exr:gmx-wilf-equality
Complete graphs and odd cycles reach the bound. For the converse, first let $H$ be a proper induced subgraph. Take a unit eigenvector of $H$ for $\lambda_1(H)$ with nonnegative entries, which exists by @eq:gmx-perron-chain, and extend it by zeros to $\mathbf{z}$. Then $R_A(\mathbf{z}) = \lambda_1(H)$. If $\lambda_1(H) = \lambda_1(G)$, then $\mathbf{z}$ is an eigenvector of $G$ for $\lambda_1$ with a zero entry, against @prop:gmx-perron-graph. So $\lambda_1(H) < \lambda_1(G)$.

Now let $\chi(G) = 1 + \lambda_1(G)$. By @thm:vcol-szekeres-wilf some induced $H$ has $\chi(G) \le 1 + \delta(H)$. So $\delta(H) \ge \lambda_1(G) \ge \lambda_1(H) \ge \bar d(H) \ge \delta(H)$, and all are equal. Then $H = G$, and $G$ is regular of degree $\lambda_1$, with $\chi = \Delta + 1$. By Brooks's theorem (@thm:vcol-brooks), $G$ is complete or an odd cycle.
:::

::: solution exr:gmx-fiedler-paper
1. Adding the edge $ij$ adds $(x_i - x_j)^2 \ge 0$ to the numerator of @eq:gmx-fiedler-min for each $\mathbf{x}$. So the minimum does not decrease.
2. Let $v$ have degree $\delta$, and let $\mathbf{x} = \mathbf{e}_v - \frac1n\mathbf{1}$. Then $\sum_i x_i = 0$ and, since $L\mathbf{1} = \mathbf{0}$, $\mathbf{x}^{\mathsf T}L\mathbf{x} = \mathbf{e}_v^{\mathsf T}L\mathbf{e}_v = \delta$. Also $\mathbf{x}^{\mathsf T}\mathbf{x} = 1 - \frac1n$. So $\mu_2 \le \delta n/(n - 1)$.
3. $\delta \le n - 1$, so $\mu_2 \le n$. Equality needs $\delta = n - 1$, so $G = K_n$, and $\mu_2(K_n) = n$.
:::
