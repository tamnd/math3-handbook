---
title: Exercises
---

::: exercise exr:glim-two-blocks {level=1}
Let $W$ be the step function with two blocks of length $\frac{1}{2}$ and the values $w_{11} = 1$, $w_{12} = w_{21} = \frac{1}{2}$ and $w_{22} = 0$. Find $t(K_2, W)$ and $t(K_3, W)$.
:::

::: exercise exr:glim-constant {level=1}
Let $0 \le p \le 1$. Find $t(H, W)$ for the constant $W = p$ and every graph $H$. For which $H$ is it the same number for all $p$?
:::

::: exercise exr:glim-path-c5 {level=1}
Let $P$ be the path with two edges. How many maps from $P$ to the cycle $C_5$ take edges to edges? How many of them are injective? Find $t(P, C_5)$.
:::

::: exercise exr:glim-complete-bipartite {level=1}
Draw the graphon of $K_{n,n}$ when all vertices of one side come before those of the other side. Which graph with two vertices has the same graphon? Find the densities of $K_2$, $C_4$ and $K_3$.
:::

::: exercise exr:glim-cut-l1 {level=2}
1. Show that $\lVert U \rVert_\square \le \lVert U \rVert_1$ for every bounded symmetric function $U$, with equality for $U \ge 0$.
2. Let $n = 2^k$. The rows and columns of the matrix $u$ have as names the 0-1 vectors of length $k$, and $u_{ij} = (-1)^{i \cdot j}$ with $i \cdot j = i_1 j_1 + \dots + i_k j_k$. Let $U$ be the step function with $n$ blocks of the same length and these values. Show that $\lVert U \rVert_1 = 1$ and $\lVert U \rVert_\square \le \frac{1}{\sqrt{n}}$.
:::

::: exercise exr:glim-cut-functions {level=2}
1. Let $f$ and $g$ be Borel functions on $[0, 1]$ with values in $[-1, 1]$. Show that $\big\lvert \int f(x) \, U(x, y) \, g(y) \, dx \, dy \big\rvert \le 4 \lVert U \rVert_\square$ for every bounded symmetric function $U$.
2. Find $U \ne 0$, $f$ and $g$ with equality.
:::

::: exercise exr:glim-distance-zero {level=2}
1. Let $U = 1$ on $[0, \frac{1}{2}]^2$ and on $[\frac{1}{2}, 1]^2$, and $U = 0$ elsewhere. Let $W(x, y) = 1$ if the second binary digits of $x$ and $y$ are equal, and $W(x, y) = 0$ otherwise. Show that $\delta_\square(U, W) = 0$, and find $\lVert U - W \rVert_1$.
2. Let $U(x, y) = xy$ and $W(x, y) = \{2x\}\{2y\}$, where $\{z\}$ is the fractional part of $z$. Show that $\delta_\square(U, W) = 0$, but that $\lVert U - W^\varphi \rVert_\square > 0$ for each rearrangement $\varphi$. (Cut $[0, 1]$ into $2n$ equal intervals and permute them.)
:::

::: exercise exr:glim-stars {level=2}
Let $K_{1,r}$ be the star with $r \ge 1$ edges.

1. Show that $t(K_{1,r}, W) = \int_0^1 d_W(x)^r \, dx$.
2. For $r \ge 2$, show that $t(K_{1,r}, W) = t(K_2, W)^r$ if and only if $d_W$ is constant almost everywhere.
3. Find $t(K_{1,r}, W)$ for the graphon $W(x, y) = 1$ for $x + y \ge 1$ and 0 otherwise.
:::

::: exercise exr:glim-c4-equality {level=2}
Let $W$ be a graphon with $t(C_4, W) = p^4$ for $p = t(K_2, W)$. Show that $W = p$ almost everywhere. (Use the equality in both steps of @eq:glim-four-cycle, and compute $t(C_4, U)$ for $U = W - p$. Then show that $t(C_4, U) = 0$ implies $U = 0$.)
:::

::: exercise exr:glim-triangle-fails {level=2}
Let $W$ be the step function with two blocks of length $\frac{1}{2}$, the value $a$ on the two diagonal blocks and $b$ on the other two, and let $p = \frac{a+b}{2}$. Show that $t(K_3, W) = p^3 + \left( \frac{a - b}{2} \right)^3$. For which $p$ with $0 < p < 1$ is there such a graphon with the edge density $p$ and fewer triangles than the constant $p$?
:::

::: exercise exr:glim-bipartite {level=2}
Show that a graph with the Sidorenko property is bipartite. Show also that for a bipartite graph $H$ with $h$ vertices, none of them isolated, and with $e(H) \ge 1$, every graphon $W$ of the form $W(x, y) = \mathbf{1}_S(x) \mathbf{1}_S(y)$ satisfies @eq:glim-sidorenko.
:::

::: exercise exr:glim-c6 {level=2}
Let $G$ be a graph with $n$ vertices, and let $\lambda_1 \ge \dots \ge \lambda_n$ be the eigenvalues of its adjacency matrix (@thm:spectral-real).

1. Show that $t(C_6, G) = \frac{1}{n^6} \sum_i \lambda_i^6$ and $t(C_4, G) = \frac{1}{n^4} \sum_i \lambda_i^4$.
2. Show that $\lambda_1 \ge n \, t(K_2, G)$, and conclude that $C_6$ has the Sidorenko property.
3. Show that $t(C_6, W)^2 \le t(C_4, W)^3$ for every graphon $W$.
:::

::: exercise exr:glim-weak {level=3}
Prove @lem:glim-weak in these steps. For a finite partition $\mathcal{P}$ of $[0, 1]$ into Borel sets let $q(\mathcal{P}) = \int W_{\mathcal{P}}^2$.

1. Let $\mathcal{P}'$ refine $\mathcal{P}$. Show that $q(\mathcal{P}') = q(\mathcal{P}) + \int (W_{\mathcal{P}'} - W_{\mathcal{P}})^2$.
2. Suppose that $\lvert \int_{S \times T} (W - W_{\mathcal{P}}) \rvert > \varepsilon$ for some sets $S$ and $T$. Cut each part of $\mathcal{P}$ by $S$ and by $T$. Show that $q$ grows by more than $\varepsilon^2$.
3. Finish the proof. Why is there no circle, although @thm:glim-compactness uses the lemma?
:::

::: exercise exr:glim-not-l1-compact {level=3}
Find graphons $W_1, W_2, \dots$ such that for no subsequence $(W_{n_j})$ there are a graphon $U$ and rearrangements $\varphi_j$ with $\lVert W_{n_j}^{\varphi_j} - U \rVert_1 \to 0$. (Use @exr:glim-cut-l1, and graphons with only the values 0 and 1.)
:::

::: exercise exr:glim-disjoint-copies {level=3}
1. Let $kH$ be the disjoint union of $k \ge 1$ copies of $H$. Show that $kH$ has the Sidorenko property if and only if $H$ has it.
2. Let $H$ be a graph with $e(H) \ge 1$, and suppose that there is a $c > 0$ with $t(H, G) \ge c \, t(K_2, G)^{e(H)}$ for all graphs $G$ with at least one vertex. Show that $H$ has the Sidorenko property. (For graphs $G$ and $G'$ let $G \times G'$ have the vertex set $V(G) \times V(G')$, with $(u, u')$ adjacent to $(v, v')$ if $uv$ and $u'v'$ are edges. Find $t(H, G \times G')$.)
:::

::: exercise exr:glim-growing {level=3}
Let $s > 0$. The vertices $1, 2, 3, \dots$ arrive one after the other, and the vertex $j$ is joined to each older vertex $i < j$ with probability $\left( \frac{i}{j} \right)^s$, all choices independent. Let $G_n$ be the graph on the first $n$ vertices, and let $W(x, y) = \left( \frac{\min(x, y)}{\max(x, y)} \right)^s$ for $x, y > 0$, and 0 elsewhere.

1. Show that almost surely $\lVert W_{G_n} - W \rVert_\square \to 0$. (Compare $W_{G_n}$ with the step function of the probabilities as in part (a) of the proof of @thm:glim-sampling.)
2. Find the limit of $t(K_2, G_n)$. For which $s$ is it $\frac{1}{2}$? What happens for $s \to 0$ and for $s \to \infty$?
:::

::: exercise exr:glim-cube {level=4 source=hatami2010}
The 3-cube $Q_3$ has the vertices $000, 001, \dots, 111$, and two of them are adjacent if they differ in one digit. Hatami proved that all hypercubes have the Sidorenko property [@hatami2010]. Prove it for $Q_3$. Let $W$ be a graphon with $p = t(K_2, W) > 0$. Let $R$ be the graph with the vertices $a, b, c, a', b', c'$ and the 7 edges $ab, bc, a'b', b'c', aa', bb', cc'$: two squares with a common edge.

1. The map that exchanges the first two digits is a symmetry of $Q_3$. It fixes the four vertices $000, 001, 110, 111$. Fix their points, and show that $t(Q_3, W) = \int_{[0,1]^4} W(x_1, x_2) W(x_3, x_4) \, k(x_1, x_2, x_3, x_4)^2 \, dx$, where $k$ is an integral over two variables.
2. Conclude with the inequality of Cauchy and Schwarz that $t(Q_3, W) \ge \dfrac{t(R, W)^2}{p^2}$.
3. Show in the same way that $t(R, W) \ge \dfrac{t(C_4, W)^2}{p}$, and finish the proof.
4. Why does @thm:glim-cfs not apply to $Q_3$?
:::

::: exercise exr:glim-ten-graphs {level=2 compute=true}
Use `Sample`, `Product` and `Density` of `examples/D7/limits`. Take samples $G$ with 100 points from $W(x, y) = xy$ and compute $t(H, G)$ for the paths with 1, 2 and 3 edges, $K_{1,3}$, $K_3$, $C_4$, $C_5$, $C_6$, $K_4$ and $K_{2,3}$. Compare with @eq:glim-product-density. Is the mean over many samples equal to the limit?
:::

::: exercise exr:glim-lean-walks {level=2 lean=true}
A *walk with one edge* in a finite graph is an ordered pair of adjacent vertices, and a *walk with two edges* is a triple $(u, v, w)$ with $uv$ and $vw$ edges. Prove in Lean with Mathlib that for a graph with $n$ vertices the square of the number of walks with one edge is at most $n$ times the number of walks with two edges. How does this follow from @exr:glim-stars?
:::

## Talk about it

- Explain to a friend how a photograph with only black and white dots can look gray, and what this has to do with the limit of random graphs.
- The cut distance ignores the names of the points. Where in this chapter would the theorems be false with $\lVert U - W \rVert_\square$ in place of $\delta_\square(U, W)$?
- *Teach it.* Give each student a random number between 0 and 1. Let each pair with the numbers $x$ and $y$ shake hands if a third random number is smaller than $xy$. Count handshakes and triangles, and compare with $\frac{1}{4}$ and $\frac{1}{27}$ of all ordered pairs and triples.
- Project: Take a real network. Sort its vertices by their degrees, and draw the averages of its matrix on a grid with 10 rows. Write down a graphon that is close to the picture, take samples from it, and compare the densities of small graphs.
