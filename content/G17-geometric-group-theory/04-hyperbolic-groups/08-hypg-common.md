---
title: How common are they?
---

## A finite complex for the group

A set of points in a metric space gives a simplicial complex: join points that are not too far apart.

::: definition def:hypg-rips (Rips complex)
Let $Y$ be a metric space and $r > 0$. The **Rips complex** $P_r(Y)$ is the simplicial complex with the vertex set $Y$, in which a finite nonempty subset of $Y$ is a simplex if its diameter is at most $r$.
:::

For $G = \mathbb{Z}^2$ and $r = 1$ it is the grid, with a hole in each square. For a larger $r$ these holes are filled. In a hyperbolic group one large radius fills all holes of all dimensions.

::: theorem thm:hypg-rips (The Rips complex is contractible)
Let $G$ be $\delta$-hyperbolic for a finite generating set, and let $r \geq 4\delta + 2$. Then $P_r(G)$ is contractible.
:::

::: proof
Let $h$ be the largest integer with $h \leq \frac r2$. Then $h \geq 1$ and $h > \frac r2 - 1 \geq 2\delta$. Let $Q_n$ be the subcomplex of all simplices with vertices in $B(n)$. Any two points of $B(h)$ have a distance of at most $r$, so $Q_h$ is one simplex with its faces.

*A push towards $1$.* Let $n > h$. For each $v \in G$ with $|v| = n$ choose a geodesic from $1$ to $v$, and let $v'$ be the vertex on it with $d(v, v') = h$. We claim: if $u \in B(n)$ and $d(u, v) \leq r$, then $d(u, v') \leq r$. The point $v'$ is within $\delta$ of a point $w$ of $[u, v]$ or $[1, u]$. In the first case $d(v, w) \geq h - \delta$ and $d(u, v') \leq r - (h - \delta) + \delta \leq r$. In the second case $|w| \geq n - h - \delta$, and $d(u, v') \leq n - (n - h - \delta) + \delta = h + 2\delta \leq \frac r2 + 2\delta \leq r$.

Let $\varphi$ map each $v$ with $|v| = n$ to $v'$ and each vertex of $Q_{n-1}$ to itself. Let $\sigma$ be a simplex of $Q_n$. By the claim, used once or twice, any two vertices in $\sigma \cup \varphi(\sigma)$ have a distance of at most $r$. So $\sigma \cup \varphi(\sigma)$ is a simplex. Hence $\varphi$ is simplicial, and the segments from $x$ to $\varphi(x)$ give a homotopy $\Phi_n$ in $Q_n$ from the identity to a map $Q_n \to Q_{n-1}$. It fixes the points of $Q_{n-1}$.

*Infinitely many pushes.* Define $H \colon P_r(G) \times [0, 1] \to P_r(G)$ as follows. A point of $Q_n$ with $n > h$ stays where it is for $0 \leq t \leq 2^{-n}$. For $m = n, n - 1, \dots, h + 1$ it moves by $\Phi_m$ in the time from $2^{-m}$ to $2^{-m+1}$. From the time $2^{-h}$ on it stays in $Q_h$. For a point of $Q_n$ and for $n + 1$ this gives the same motion, so $H$ is well defined. It is continuous on each finite complex $Q_n$ times $[0, 1]$, so it is continuous, by @lem:cw-topology and @lem:htpy-quotient-product. At the time $1$ all points are in the simplex $Q_h$, which is contractible.
:::

::: corollary cor:hypg-finite-complex (Hyperbolic groups without torsion)
Let $G$ be a hyperbolic group in which only $1$ has finite order. Then there is a finite CW complex with the fundamental group $G$ and a contractible universal cover.
:::

::: proof
$G$ acts on $P = P_r(G)$ by left multiplication. If $g$ maps a point in the interior of a simplex $\sigma$ to itself, then $g\sigma = \sigma$. So $g$ permutes the finitely many vertices of $\sigma$, and some $g^k$ with $k \geq 1$ fixes a vertex $y$. From $g^ky = y$ we get $g^k = 1$, so $g = 1$. The action is free.

Take the barycentric subdivision of $P$. Its vertices are the barycentres of the simplices of $P$, and two barycentres of simplices of the same dimension are never joined by an edge. So for $g \neq 1$ the open stars of a vertex $b$ and of $gb \neq b$ are disjoint. These stars cover $P$, so this is a covering space action (@def:covr-action). By @thm:covr-orbit the quotient $P/G$ has the universal cover $P$ and the fundamental group $G$. Each simplex can be moved to one that contains the vertex $1$, and there are finitely many of these. So $P/G$ is a finite CW complex.
:::

With torsion the action has fixed points: if $g$ has finite order and $r$ is large, then $\langle g \rangle$ is a simplex, and $g$ fixes its barycentre. Chapter 8 studies such complexes.

## Many relators, few relators

The next results are stated without proof, and nothing later in this chapter uses them.

*Small cancellation.* Let $R$ be a finite set of cyclically reduced words. A piece is a common beginning of two different words of $R^{\pm}$. If each piece of $r \in R^{\pm}$ has fewer than $\frac16 \ell(r)$ letters, then $\langle S \mid R \rangle$ is a Dehn presentation, and the group is hyperbolic [@bridsonhaefliger1999, Chapter V; @ollivier2005, Section I.1]. For the surface group of genus $g$ a piece has one letter, and the relator has $4g \geq 8$ letters.

*Random groups.* Fix $m \geq 2$ generators and a density $0 < d < 1$. For a length $\ell$ choose $(2m - 1)^{d\ell}$ relators independently and uniformly among the reduced words of length $\ell$. This is a random group of density $d$. A property holds with high probability if its probability tends to $1$ for $\ell \to \infty$. Gromov's theorem [@ollivier2005, Section I.2] says with high probability:

- for $d < \frac12$ the group is infinite, hyperbolic and without torsion;
- for $d > \frac12$ the group has one or two elements.

@fig:hypg-density shows more theorems on this line. For $d < \frac15$ the presentation with the chosen relators is a Dehn presentation, and for $d > \frac15$ it is not. For $d > \frac13$ the group has property (T), which Chapter 11 defines [@zuk2003; @kotowski2013]. So in this model most groups are hyperbolic.

::: figure fig:hypg-density {fig=g17-hypg-density width=1.0}
The density $d$ of a random group from $0$ to $1$ and properties that hold with high probability. Each bar covers the densities of one theorem.
:::

*Finite quotients.* A free group has enough finite quotients to see each element that is not $1$ (Section 1.8). Does each hyperbolic group have this property? This was an open question for more than thirty years. Preprints of 2026 answer it with no: Sandhu and Thom construct a hyperbolic group without torsion that is not residually finite [@sandhuthom2026]. We have not checked the proof.

::: check chk:hypg-common
1. For $G = \mathbb{Z}$ with the generator $1$, what is $P_1(G)$? What is the dimension of $P_r(G)$ for an integer $r$?
2. How many relators does the model choose for $m = 2$, $\ell = 10$ and $d = \frac12$? How many reduced words of length $10$ are there?
:::
