---
title: The problem of Plateau
---

Plateau studied soap films in wire frames [@plateau1873]. A mathematical form of his question asks for a surface of least area with a given boundary. For currents the answer is now short.

::: definition def:fefl-minimizing (Mass-minimizing current)
An integral current $T$ of dimension $m \ge 1$ with compact support is a **mass-minimizing current** if $\mathbf{M}(T) \le \mathbf{M}(T')$ for each integral current $T'$ with compact support and $\partial T' = \partial T$.
:::

::: theorem thm:fefl-plateau (Integral currents of least mass) {lean="none: Mathlib has no currents"}
Let $1 \le m \le n$, and let $S$ be an integral current of dimension $m - 1$ on $\mathbb{R}^n$ with compact support and $\partial S = 0$. For $m = 1$ suppose instead that $S(1) = 0$. Then there is a mass-minimizing current $T$ with $\partial T = S$. Its support lies in the convex hull of $\operatorname{supp} S$.
:::

::: proof
For $S = 0$ take $T = 0$. Let $S \ne 0$, let $C$ be the convex hull of $\operatorname{supp} S$, which is compact, and let $a \in C$. The set of fillings is not empty: for $m \ge 2$ it contains the cone $C_a(S)$ by @cor:curr-integral-cone. For $m = 1$ and $S = \sum_i z_i [\![p_i]\!]$ it contains $\sum_i z_i [\![a, p_i]\!]$, because $\sum_i z_i = S(1) = 0$.

Let $\mu$ be the infimum of the masses of the integral fillings with compact support, and let $T_j$ be fillings with $\mathbf{M}(T_j) \to \mu$. Let $p \colon \mathbb{R}^n \to C$ be the nearest point map. It has the Lipschitz constant $1$ and fixes $\operatorname{supp} S$. By @prop:curr-rectifiable-image and @prop:curr-lipschitz-image the image $p_\# T_j$ is integral, with the boundary $S$, support in $C$, and at most the mass of $T_j$. So we may assume $\operatorname{supp} T_j \subset C$.

Now the $T_j$ lie in one ball, and $\mathbf{M}(T_j) + \mathbf{M}(\partial T_j)$ is bounded, because $\partial T_j = S$. By @thm:fefl-compactness a subsequence converges to an integral current $T$ with $\mathbf{M}(T) \le \mu$. The support of $T$ lies in $C$, and $\partial T = \lim \partial T_j = S$. So $\mathbf{M}(T) = \mu$.
:::

In the case $m = n$ the filling is unique by @cor:curr-constancy, and nothing has to be minimized. In fact *each* mass-minimizing current has its support in the convex hull (@exr:fefl-hull). The flat distance also shows that limits keep the property.

::: corollary cor:fefl-limits (Limits of mass-minimizing currents) {lean="none: Mathlib has no currents"}
Let $T_j \in \mathcal{I}_m(B, K)$ with $m \ge 1$ be mass-minimizing, and let $T_j \to T$ weakly. Then $T$ is mass-minimizing, and $\mathbf{M}(T_j) \to \mathbf{M}(T)$.
:::

::: proof
By @thm:fefl-closure and @cor:fefl-weak-flat, $T$ is integral and $T_j - T = A_j + \partial B_j$ with integral currents and $\mathbf{M}(A_j) \to 0$. Let $X$ be integral with compact support and $\partial X = \partial T$. Then $\partial (X + A_j) = \partial T_j$. So $\mathbf{M}(T_j) \le \mathbf{M}(X) + \mathbf{M}(A_j)$, and @eq:curr-lsc gives
$$ \mathbf{M}(T) \le \liminf_j \mathbf{M}(T_j) \le \limsup_j \mathbf{M}(T_j) \le \mathbf{M}(X) . $$
So $T$ is mass-minimizing. For $X = T$ all four numbers are equal.
:::

## Two examples

::: example ex:fefl-circles (Two circles)
Take the unit circles in the planes $x_3 = 0$ and $x_3 = h$, with opposite orientations. Three fillings compete, as in @fig:fefl-annulus. The cylinder between them has the area $2\pi h$. The two flat discs have the area $2\pi \approx 6.2832$. The third is a catenoid, with the radius $r(z) = c \cosh \frac zc$ at the height $z$ over the middle plane. It needs a number $c$ with $c \cosh \frac{h}{2c} = 1$, and its area is
$$ 2\pi \int_{-h/2}^{h/2} r \, \sqrt{1 + r'^2} \, dz = 2\pi c \int_{-h/2}^{h/2} \cosh^2 \frac zc \, dz = \pi \Big( c^2 \sinh \frac hc + c h \Big) . $$ {#eq:fefl-catenoid}
For $h = 1$ the larger solution is $c = 0.8483$, and the area is $5.992$. This is less than the area of the discs. For $h = 1.2$ it is $c = 0.7451$, and the area $7.000$ is more. So the best of the three changes its shape between the two distances. @exr:fefl-catenoid finds the place.

Now give both circles the *same* orientation, so that $S(x_1 \, dx^2) = 2\pi$. Then each filling has $T(dx^1 \wedge dx^2) = 2\pi$, so $\mathbf{M}(T) \ge 2\pi$, and the two discs are mass-minimizing for every $h > 0$. The cylinder is no filling. For $h \to 0$ the discs tend to one disc with the multiplicity $2$.
:::

::: figure fig:fefl-annulus {fig=n20-fefl-annulus width=0.95}
(a) Two circles seen from the side, with the catenoid between them and the two flat discs. (b) The areas of three fillings against the distance $h$. The curve of the catenoid ends where no catenoid fits any more.
:::

::: example ex:fefl-square (Two pairs of segments)
Let $S = [\![(1, 0)]\!] + [\![(0, 1)]\!] - [\![(0, 0)]\!] - [\![(1, 1)]\!]$ be the four corners of the unit square with alternating signs. Two horizontal sides fill $S$, and so do two vertical sides (@fig:fefl-square). Both have the mass $2$. No filling has less. To see this, let $u(x)$ be the distance from $x$ to the set $\{(0, 0), (1, 1)\}$. It has the Lipschitz constant $1$, and $S(u) = 1 + 1 - 0 - 0 = 2$. For the mollified functions $u_\varepsilon$ we have $|du_\varepsilon| \le 1$, so each filling has $\mathbf{M}(T) \ge T(du_\varepsilon) = S(u_\varepsilon) \to 2$. So the solution of @thm:fefl-plateau is not always unique.
:::

::: figure fig:fefl-square {fig=n20-fefl-square width=0.95}
Four points with alternating signs, and two fillings of least mass. (a) The horizontal pair. (b) The vertical pair.
:::

The last argument proves a lower bound for all competitors with one function. The next section extends it to all dimensions.

## What the theorem does not say

::: pitfall pit:fefl-plateau (Least mass is not a soap film)
@thm:fefl-plateau gives an integral current. It does not say that its support is a smooth surface, and @ex:fefl-cusp shows a singular one. It says nothing about the topological type. Douglas [@douglas1931] and Radó [@rado1930] solved a different problem: they minimize the area among images of a disc. A current may use handles or several pieces, so its area can be smaller. Soap films are not covered either. Three films can meet along an edge at equal angles, and no choice of orientations and whole multiplicities $1$ makes the edge disappear from the boundary. Reifenberg [@reifenberg1960] treated sets instead of currents. Chapter 10 has a kind of weak surface that needs no orientation.
:::

The mass counts multiplicities. For real multiplicities the analogous theorem has a shorter proof: weak compactness and @eq:curr-lsc are enough. But the solution may be spread out. In @ex:fefl-square the average of the two pairs also has the mass $2$, with the multiplicity $\frac12$ on all four sides.

::: check chk:fefl-plateau
1. Let $S = 2 [\![q]\!] - 2 [\![p]\!]$. Which currents of dimension $1$ are mass-minimizing with the boundary $S$?
2. Where does the proof of @thm:fefl-plateau use that the nearest point map fixes $\operatorname{supp} S$?
3. For the two circles of opposite orientation at the distance $h = 0.5$ the catenoid has the area $3.108$. Compare it with the cylinder and the discs.
:::
