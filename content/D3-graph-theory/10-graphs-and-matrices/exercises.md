---
title: Exercises
---

::: exercise exr:gmx-star-spectrum {level=1 compute=true}
Find the spectrum and the Laplacian spectrum of the star $K_{1,3}$ by hand. Check both with `Eigenvalues` in `examples/D3/spectral`.
:::

::: exercise exr:gmx-kite-trees {level=1 compute=true}
Let $G$ be $K_4$ minus one edge. Find $\tau(G)$ as $\det L_v$, and again from the Laplacian spectrum $0, 2, 4, 4$. Check the number with `TreeCount`.
:::

::: exercise exr:gmx-tutte-c4 {level=1}
Write down the Tutte matrix of the cycle $1, 2, 3, 4$ and compute its determinant. Which monomials come from the two perfect matchings?
:::

::: exercise exr:gmx-complete-bipartite-trees {level=2}
Show that the Laplacian spectrum of $K_{p,q}$ is $0$, $q$ with multiplicity $p - 1$, $p$ with multiplicity $q - 1$, and $p + q$. Deduce $\tau(K_{p,q}) = p^{q-1}q^{p-1}$.
:::

::: exercise exr:gmx-star-lambda {level=2}
Show that $\lambda_1(K_{1,n-1}) = \sqrt{n - 1}$. Then show that $\lambda_1(G) \ge \sqrt{\Delta(G)}$ for every graph $G$, with a test vector in @thm:rayleigh.
:::

::: exercise exr:gmx-petersen-trees {level=2 compute=true}
Find the Laplacian spectrum of the Petersen graph from its spectrum, and show that it has 2000 spanning trees. Check the number with `TreeCount`.
:::

::: exercise exr:gmx-cube-ratio {level=2}
Use @thm:gmx-ratio-bound to show $\alpha(Q_d) \le 2^{d-1}$, and find an independent set of this size. What does @thm:gmx-hoffman give for $Q_d$?
:::

::: exercise exr:gmx-complement-laplacian {level=2}
Show that $L(\bar G) = nI - J - L(G)$, and that the Laplacian eigenvalues of $\bar G$ are $0$ and the numbers $n - \mu_i$ for $i = 2, \dots, n$. Use this to show $\tau(K_n - e) = (n - 2)n^{n-3}$.
:::

::: exercise exr:gmx-lagrange {level=3}
Apply @thm:gmx-cauchy-binet to the $2 \times m$ matrix $M$ with the rows $(a_1, \dots, a_m)$ and $(b_1, \dots, b_m)$, and $N = M^{\mathsf T}$. Derive Lagrange's identity
$$ \Big( \sum_i a_i^2 \Big) \Big( \sum_i b_i^2 \Big) - \Big( \sum_i a_ib_i \Big)^2 = \sum_{i < j} (a_ib_j - a_jb_i)^2 , $$
and deduce the Cauchy-Schwarz inequality.
:::

::: exercise exr:gmx-complete-digraph-circuits {level=3 compute=true}
Let $K_n^{*}$ be the directed graph on $n$ vertices with both arcs between each two vertices. Show that $\operatorname{ec}(K_n^{*}) = n^{n-2}\big((n-2)!\big)^n$. Check the cases $n = 3$ and $n = 4$ with `EulerCircuits`.
:::

::: exercise exr:gmx-find-matching {level=3}
Find a perfect matching with @alg:gmx-tutte-test: go through the edges once, and delete an edge when the graph without it still passes the test. Show that, when all the tests answer correctly, the edges that remain form a perfect matching. Bound the probability of an error by $mn/q$.
:::

::: exercise exr:gmx-odd-cycle-bounds {level=3}
Let $n$ be odd. Compute Hoffman's bound and the ratio bound for $C_n$, and compare them with $\chi(C_n) = 3$ and $\alpha(C_n) = (n - 1)/2$.
:::

::: exercise exr:gmx-three-eigenvalues {level=3}
1. Show that a connected graph with exactly two distinct eigenvalues is complete.
2. Let $G$ be connected and $k$-regular with exactly three distinct eigenvalues $k$, $\theta$ and $\eta$. Show that $(A - \theta I)(A - \eta I) = \frac{(k - \theta)(k - \eta)}{n} J$, and deduce that $G$ has diameter 2.
:::

::: exercise exr:gmx-kirchhoff {level=4}
Let $u$ and $v$ be two vertices of a connected graph $G$, and let $G_{uv}$ be the multigraph in which $u$ and $v$ are merged into one vertex, with the edges between them dropped.

1. Show that the matrix $L$ of $G$ with the rows and the columns of $u$ and $v$ deleted has the determinant $\tau(G_{uv})$.
2. If each edge is a resistor of 1 ohm, Kirchhoff's laws [@kirchhoff1847] give the resistance $\tau(G_{uv})/\tau(G)$ between $u$ and $v$. Check this for two adjacent vertices of $C_4$ with the rules for resistors in series and in parallel.
:::

::: exercise exr:gmx-kasteleyn-8 {level=4 compute=true}
Evaluate the product of @thm:gmx-kasteleyn for the $8 \times 8$ board with a short program, and show that it gives 12,988,816. Kasteleyn's paper [@kasteleyn1961] did this count first.
:::

::: exercise exr:gmx-schwartz-degrees {level=4}
Let $p$ be a polynomial, not zero, of degree at most $d_i$ in the variable $x_i$, and choose each $s_i$ uniformly from a finite set $S_i$. Adapt the proof of @thm:gmx-schwartz-zippel to show $\Pr[p(s_1, \dots, s_m) = 0] \le \sum_i d_i/|S_i|$. Schwartz proved a bound of this kind [@schwartz1980].
:::

::: exercise exr:gmx-wilf-equality {level=4}
Let $G$ be connected. Show that $\chi(G) = 1 + \lambda_1(G)$ if and only if $G$ is complete or an odd cycle [@wilf1967]. First show that a proper induced subgraph $H$ of $G$ has $\lambda_1(H) < \lambda_1(G)$, with @prop:gmx-perron-graph.
:::

::: exercise exr:gmx-fiedler-paper {level=4}
These facts are in Fiedler's paper [@fiedler1973].

1. Show that adding an edge to $G$ does not decrease $\mu_2$.
2. Show that $\mu_2 \le \frac{n}{n-1}\,\delta(G)$, with a test vector in @eq:gmx-fiedler-min.
3. Deduce that $\mu_2 \le n$, with equality only for $K_n$.
:::
