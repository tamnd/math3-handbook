---
title: How common are they?
---

## A finite complex for the group

::: definition def:hypg-rips (Rips complex)
Let $Y$ be a metric space and $r > 0$. The **Rips complex** $P_r(Y)$ is the simplicial complex with the vertex set $Y$, in which a finite nonempty subset of $Y$ is a simplex if its diameter is at most $r$.
:::

For $\mathbb{Z}^2$ and $r = 1$ it is the grid, with a hole in each square. In a hyperbolic group each large $r$ fills all holes of all dimensions.

::: theorem thm:hypg-rips (The Rips complex is contractible)
Let $G$ be $\delta$-hyperbolic for a finite generating set, and let $r \geq 4\delta + 2$. Then $P_r(G)$ is contractible.
:::

::: proof
Let $h$ be the largest integer with $h \leq \frac r2$. Then $h \geq 1$ and $h > \frac r2 - 1 \geq 2\delta$. Let $Q_n$ be the subcomplex of all simplices with vertices in $B(n)$. Then $Q_h$ is one simplex with its faces.

*A push towards $1$.* Let $n > h$. For each $v \in G$ with $|v| = n$ choose a geodesic from $1$ to $v$, and let $v'$ be the vertex on it with $d(v, v') = h$. We claim: if $u \in B(n)$ and $d(u, v) \leq r$, then $d(u, v') \leq r$. The point $v'$ is within $\delta$ of a point $w$ of $[u, v]$ or $[1, u]$. In the first case $d(v, w) \geq h - \delta$ and $d(u, v') \leq r - (h - \delta) + \delta \leq r$. In the second case $|w| \geq n - h - \delta$, and $d(u, v') \leq n - (n - h - \delta) + \delta = h + 2\delta \leq \frac r2 + 2\delta \leq r$.

Let $\varphi$ map each $v$ with $|v| = n$ to $v'$ and each vertex of $Q_{n-1}$ to itself. Let $\sigma$ be a simplex of $Q_n$. By the claim, used once or twice, any two vertices in $\sigma \cup \varphi(\sigma)$ have a distance of at most $r$. So $\sigma \cup \varphi(\sigma)$ is a simplex. Hence $\varphi$ is simplicial, and the segments from $x$ to $\varphi(x)$ give a homotopy $\Phi_n$ in $Q_n$ from the identity to a map $Q_n \to Q_{n-1}$. It fixes the points of $Q_{n-1}$.

*Infinitely many pushes.* Define $H \colon P_r(G) \times [0, 1] \to P_r(G)$ as follows. A point of $Q_n$ with $n > h$ stays where it is for $0 \leq t \leq 2^{-n}$. For $m = n, n - 1, \dots, h + 1$ it moves by $\Phi_m$ in the time from $2^{-m}$ to $2^{-m+1}$. From the time $2^{-h}$ on it stays in $Q_h$. For $n + 1$ in place of $n$ this gives the same motion, so $H$ is well defined. It is continuous on each $Q_n \times [0, 1]$, so it is continuous, by @lem:cw-topology and @lem:htpy-quotient-product. At the time $1$ all points are in the simplex $Q_h$, which is contractible.
:::

::: corollary cor:hypg-finite-complex (Hyperbolic groups without torsion)
Let $G$ be a hyperbolic group in which only $1$ has finite order. Then there is a finite CW complex with the fundamental group $G$ and a contractible universal cover.
:::

::: proof
$G$ acts on $P = P_r(G)$ by left multiplication. If $g$ fixes a point in the interior of a simplex $\sigma$, then $g$ permutes the finitely many vertices of $\sigma$, and some $g^k$ with $k \geq 1$ fixes a vertex $y$. From $g^ky = y$ we get $g^k = 1$, so $g = 1$. The action is free.

In the barycentric subdivision of $P$ no edge joins the barycentres of two simplices of the same dimension. So for $g \neq 1$ the open stars of a vertex $b$ and of $gb \neq b$ are disjoint. These stars cover $P$, so this is a covering space action (@def:covr-action). By @thm:covr-orbit the quotient $P/G$ has the universal cover $P$ and the fundamental group $G$. Each simplex can be moved to one that contains the vertex $1$, and there are finitely many of these. So $P/G$ is a finite CW complex.
:::

With torsion the action has fixed points: if $g$ has finite order and $r$ is large, then $\langle g \rangle$ is a simplex, and $g$ fixes its barycentre.

## Many relators, few relators

The next results are stated without proof, and we do not use them.

*Small cancellation.* Let $R$ be a finite set of cyclically reduced words. A piece is a common beginning of two different words of $R^{\pm}$. If each piece of $r \in R^{\pm}$ has fewer than $\frac16 \ell(r)$ letters, then $\langle S \mid R \rangle$ is a Dehn presentation, and the group is hyperbolic [@ollivier2005, Section I.1]. For the surface group of genus $g$ a piece has one letter, and the relator has $4g \geq 8$ letters.

*Random groups.* Fix $m \geq 2$ generators and a density $0 < d < 1$. For a length $\ell$ choose $(2m - 1)^{d\ell}$ relators independently and uniformly among the reduced words of length $\ell$. This is a random group of density $d$. A property holds with high probability if its probability tends to $1$ for $\ell \to \infty$. Gromov's theorem [@ollivier2005, Section I.2] says with high probability:

- for $d < \frac12$ the group is infinite, hyperbolic and without torsion;
- for $d > \frac12$ the group has one or two elements.

@fig:hypg-density shows more theorems. For $d < \frac15$ the presentation with the chosen relators is a Dehn presentation, and for $d > \frac15$ it is not. For $d > \frac13$ and lengths $\ell$ that are multiples of $3$ the group has property (T), which Chapter 8 defines [@zuk2003; @kotowski2013]. So in this model most groups are hyperbolic.

::: figure fig:hypg-density {fig=g17-hypg-density width=1.0}
Properties of a random group of density $d$ that hold with high probability. Each bar covers the densities of one theorem. The bar for property (T) is for lengths that are multiples of $3$.
:::

*Finite quotients.* Free groups are residually finite (Section 1.8). Is each hyperbolic group residually finite? This question has been open for more than thirty years. Three preprints from 2026 claim that the answer is no. In September OpenAI gave a hyperbolic group without torsion that is not residually finite [@openai2026e]. In October Sandhu and Thom built on it and gave another one with a stronger property [@sandhuthom2026]. In December Lee and Miasnikov found hyperbolic groups that are not residually finite with a new model of random groups [@leemiasnikov2026]. The preprints are not refereed, and we have not checked the proofs.

::: check chk:hypg-common
1. For $G = \mathbb{Z}$ with the generator $1$, what is $P_1(G)$? What is the dimension of $P_r(G)$ for an integer $r$?
2. How many relators does the model choose for $m = 2$, $\ell = 10$ and $d = \frac12$? How many reduced words of length $10$ are there?
:::
