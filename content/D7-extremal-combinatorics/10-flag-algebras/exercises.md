---
title: Exercises
---

::: exercise exr:flga-cycle-samples {level=1}
Find the densities $d_0, \dots, d_3$ of the four graphs on three vertices in $C_5$ and in $C_6$. Test @eq:flga-edge-density both times.
:::

::: exercise exr:flga-marked-three {level=1}
1. The complement of a flag with one root is again a flag with one root. Which flag is the complement of $\alpha_i$, for $i = 0, \dots, 5$?
2. For each of the 11 graphs on four vertices count the flags that you get when you mark one vertex. What is the sum?
:::

::: exercise exr:flga-edge-four {level=1}
Write the edge density as a combination of graphs on four vertices, by the chain rule. Use it to find the edge density of $C_5$.
:::

::: exercise exr:flga-marked-edge {level=1}
Write $e$ with the flags $\alpha_0, \dots, \alpha_5$, and take the average of each term. Check that the result is $\rho$, written with graphs on three vertices.
:::

::: exercise exr:flga-edge-square {level=2}
Work in the class of all graphs.

1. Write $e^3 = e \cdot e \cdot e$ with flags of size 4.
2. Write $[\![ e^2 ]\!]$ and $[\![ e^3 ]\!]$ with graphs. Find their values in the limit of $K_{t,t}$ in two ways.
:::

::: exercise exr:flga-many-triangles {level=2}
Let $\varphi$ be a limit of graphs, $\rho = \varphi(K_2)$ and $\tau = \varphi(K_3)$.

1. Show that $\rho^2 \le \varphi(\frac13 D_2 + D_3)$ and $\rho \ge \varphi(\frac23 D_2 + D_3)$. Deduce that $\tau \ge \rho (2\rho - 1)$.
2. Let $\rho_0 > \frac12$. Show that there are $\delta > 0$ and $n_0$ such that each graph with $n \ge n_0$ vertices and edge density at least $\rho_0$ has at least $\delta n^3$ triangles.
:::

::: exercise exr:flga-random-limit {level=2}
Let $0 \le p \le 1$. For a graph $F$ on $\ell$ vertices let $\varphi_p(F)$ be the probability that a random graph on $[\ell]$ is isomorphic to $F$. Here each pair is an edge with probability $p$, independently.

1. Show that $\varphi_p$ is a positive homomorphism $\mathcal{A}^\emptyset \to \mathbb{R}$ for the class of all graphs.
2. For which $p$ is $\varphi_p(D_0 + D_3) = \frac14$?
:::

::: exercise exr:flga-induced-path {level=2}
Find the largest value of $\varphi(D_2)$ for limits $\varphi$ of graphs. So how often can three random vertices span a path with two edges?
:::

::: exercise exr:flga-rank-one {level=2}
In @ex:flga-mantel-matrix replace $Q$ by any positive semidefinite matrix $\begin{pmatrix} a & b \\ b & c \end{pmatrix}$. Compute the three numbers $v(D_0), v(D_1), v(D_2)$. Show without limits that the bound is $\frac12$ only for one matrix, and that this matrix has rank 1.
:::

::: exercise exr:flga-mix-certificates {level=2}
Two certificates for the same class, target and $m$ give the bounds $B_1$ and $B_2$. Let $0 < \lambda < 1$.

1. Build a certificate that gives a bound of at most $\lambda B_1 + (1 - \lambda) B_2$.
2. Let $B_1 = B_2 = B$, and suppose that $B$ is the true maximum of $\varphi(T)$. For which graphs $L$ is $v(L) = B$ in the new certificate?
:::

::: exercise exr:flga-four-cycles {level=2}
Let $N$ be the flag of size 3 whose type has two *nonadjacent* roots and whose third vertex is adjacent to both. Let $N'$ be the same with *adjacent* roots. Let $K_4^-$ be $K_4$ without one edge.

1. Show that $[\![ N^2 ]\!] + [\![ N'^2 ]\!] = \frac13 C_4 + \frac13 K_4^- + K_4$.
2. Show that this is at least $\rho^4$ in every limit.
:::

::: exercise exr:flga-ten-of-fourteen {level=2}
Show that $L_4$, $L_6$, $L_7$ and $L_{11}$ in the table of @lem:flga-pentagon-certificate are not induced subgraphs of a blow-up of the pentagon. Show that the other ten are.
:::

::: exercise exr:flga-blowup-trick {level=3}
Let $T$ be a graph with $h$ vertices.

1. Let $r \ge 3$, and suppose that $\varphi(T) \le B$ for every limit of $K_r$-free graphs. Show that every $K_r$-free graph with $n$ vertices has at most $B n^h / h!$ induced subgraphs isomorphic to $T$. What does this give for $T = K_2$ and $r = 3$?
2. For limits of $C_5$-free graphs $\rho \le \frac12$, by @thm:esst-erdos-stone. Show that the conclusion of Part 1 is false for this class and $T = K_2$. Which step fails?
:::

::: exercise exr:flga-goodman-small {level=3}
The edges of $K_n$ are colored with two colors.

1. Let $n = 2k$ be even. Show that the smallest number of triangles with one color is $2 \binom k3$. For $n = 6$ this is 2.
2. Show that for $n = 7$ the smallest number is 4.
:::

::: exercise exr:flga-two-thirds {level=3}
Let $g$ be the curve of @eq:flga-razborov-curve.

1. Show, without @thm:flga-razborov, that $\frac29$ is the least triangle density of a limit with $\rho = \frac23$.
2. Show that $g'(\rho) = \frac{3 (t - 1)(t + w)}{t (t + 1)}$ inside each interval. Deduce that each arc is concave.
3. Find the slopes of $g$ on the two sides of $\rho = \frac23$, and compare them with the slope of the parabola.
:::

::: exercise exr:flga-no-finite-graph {level=3}
Let $\varphi$ be a positive homomorphism on $\mathcal{A}^\emptyset$ for the class of all graphs, and let $G$ be a graph with $n \ge 2$ vertices. Suppose that $\varphi(F) = p(F; G)$ for all graphs $F$ with at most $n$ vertices. Show that $G$ is complete or has no edges. So the limit $\varphi_{1/2}$ of @exr:flga-random-limit has no finite graph with the same densities.

*Hint.* What is $\varphi(G)$? Then use @thm:ramsey-finite.
:::

::: exercise exr:flga-complete-four {level=4 source=razborov2007}
This guided reading finds a sharp certificate for graphs without $K_4$, with $T = K_2$ and $m = 4$. Use the type 1 with the flags $e, \bar e$, and the type of two adjacent roots with the flags $N_\emptyset, N_1, N_2, N_{12}$. The index says which roots are adjacent to the third vertex.

1. Find the values of all these flags in the limit of $K_{t,t,t}$. Which combinations $a e + b \bar e$ are possible in a sharp certificate?
2. Take the squares of $e - 2\bar e$ and of $N_1 + N_2 - 2N_{12}$. Find their averages for the ten graphs $L \ne K_4$ on four vertices.
3. Find two coefficients such that $v(L) = \frac23$ for each $L$ that occurs in $K_{t,t,t}$. Check the other graphs.
4. Deduce that every $K_4$-free graph with $n$ vertices has at most $\frac{n^2}{3}$ edges.
5. Read in the source how the same algebra treats other structures than graphs.
:::

::: exercise exr:flga-list-fourteen {level=2 compute=true}
Write a program that lists the triangle-free graphs on five vertices up to isomorphism. Let it find their densities in the limit of the blow-ups of the pentagon, as exact fractions. Check that the densities add up to 1.
:::

::: exercise exr:flga-lean {level=2 lean=true}
Prove in Lean that every coloring of the edges of $K_6$ with two colors has at least two triangles with one color. Use integers $x_{ij} \in \{0, 1\}$ for the colors, and the inequality $(d - 2)(d - 3) \ge 0$ for integers $d$.
:::

## Talk about it

1. Explain to a friend how a square of a density can prove something about triangles, with the cube graph as an example.
2. A computer finds a certificate, and a second program checks it. Is this a proof? What would you want to see before you believe it?
3. The proof for the pentagons does not say why the pentagon is the best shape. Where in the certificate can you see the blow-up of the pentagon?
4. Small project: choose a small graph $T$, and find the largest density of $T$ in triangle-free graphs on 6, 7 and 8 vertices with a program. Guess the best limit.
