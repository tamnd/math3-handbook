---
title: The deformation theorem
---

A grid of cubes has finitely many faces in a ball. We move a current onto the $m$-dimensional faces and control what the motion costs. This section has the longest proof of the chapter. On a first reading you can use @thm:fefl-deformation and continue with @sec:fefl-isoperimetric.

## A map to the skeleton

The *grid* of side $\varepsilon$ consists of the cubes $\varepsilon (z + [0, 1]^n)$ with $z \in \mathbb{Z}^n$ and of their faces. The *$m$-skeleton* is the union of the $m$-dimensional faces. It contains the points with at least $n - m$ coordinates in $\varepsilon \mathbb{Z}$. Each $m$-face $F$ is parallel to $m$ coordinate axes, and $[\![F]\!]$ has the orientation of these axes in their natural order.

Let $\varepsilon = 1$ and $1 \le m \le n - 1$. In a square with $m = 1$ we can project from the center: each point $x$ except the center moves along the ray from the center to an edge. In general write each coordinate as $x_i = k_i + \frac12 + u_i$ with $k_i \in \mathbb{Z}$ and $|u_i| \le \frac12$. Let $\lambda(x)$ be twice the $(m+1)$-th smallest of the numbers $|u_1|, \dots, |u_n|$. So $0 \le \lambda \le 1$. For $\lambda(x) > 0$ let
$$ \psi(x)_i = k_i + \tfrac12 + \max \Big( -\tfrac12, \, \min \Big( \tfrac12, \, \frac{u_i}{\lambda(x)} \Big) \Big) . $$ {#eq:fefl-retraction}
So we stretch the cube from its center by the factor $\frac{1}{\lambda}$, and cut off each coordinate at the wall. If $x_i \in \mathbb{Z}$, there are two choices for $k_i$, and both give $\psi(x)_i = x_i$.

::: lemma lem:fefl-retraction (The map to the skeleton) {lean="none: Mathlib has no currents, and we use this map only for them"}

1. For $\lambda(x) > 0$ the point $\psi(x)$ lies in the $m$-skeleton and in each face that contains $x$, and $|\psi(x) - x| \le \frac12 \sqrt n$. For $x$ in the $m$-skeleton $\psi(x) = x$.
2. The function $\lambda$ has the Lipschitz constant $2$. On the set $\{\lambda \ge r\}$ with $0 < r \le 1$ the map $\psi$ has the Lipschitz constant $\frac{2 \sqrt n}{r}$.
3. $\int_{[0, 1]^n} \lambda(x)^{-m} \, dx \le 1 + m \binom{n}{m+1}$.
:::

::: proof
1. At most $m$ of the $|u_i|$ are smaller than $\frac12 \lambda(x)$. All other coordinates of $\psi(x)$ are at a wall, so they are whole. Each coordinate stays in $[k_i, k_i + 1]$, on its side of the middle, so it moves by at most $\frac12$. If $x$ is in the $m$-skeleton, then at least $n - m$ of the $|u_i|$ are $\frac12$. So $\lambda(x) = 1$, and nothing moves.

2. The number $|u_i|$ is the distance from $x_i$ to $\frac12 + \mathbb{Z}$, so it has the Lipschitz constant $1$. The $(m+1)$-th smallest of $n$ numbers changes by at most $\delta$ if each number changes by at most $\delta$. This proves the claim for $\lambda$. The coordinate $\psi(x)_i$ is a function of $x_i$ and of $\lambda(x)$ on the convex set $\mathbb{R} \times [r, 1]$. This function is continuous and piecewise smooth. Its derivative by $x_i$ is at most $\frac1r$. Its derivative by $\lambda$ is at most $\frac{|u_i|}{\lambda^2} \le \frac{1}{2r}$, because it is $0$ for $|u_i| > \frac \lambda2$. So $|\psi(x)_i - \psi(y)_i| \le \big( \frac1r + \frac{2}{2r} \big) |x - y|$.

3. Let $0 < t \le 1$. If $\lambda(x) < t$, then $|u_i| < \frac t2$ for at least $m + 1$ indices $i$. For each choice of $m + 1$ indices this set has the measure $t^{m+1}$ in the unit cube. So $|\{ \lambda < t \}| \le \binom{n}{m+1} t^{m+1}$, and
$$ \int_{[0, 1]^n} \lambda^{-m} \, dx = \int_0^\infty \big| \{ \lambda^{-m} > s \} \big| \, ds \le 1 + \binom{n}{m+1} \int_1^\infty s^{-(m+1)/m} \, ds = 1 + m \binom{n}{m+1} . $$ {#eq:fefl-average}
:::

The points with $\lambda = 0$ form the dual skeleton, which has dimension $n - m - 1$. For $n = 2$ and $m = 1$ these are the centers of the squares. Near them $\psi$ stretches without bound (@fig:fefl-center). A given current may lie near such points. But part 3 says that the stretching is integrable to the power $m$. So for most positions of the grid it does little harm.

::: figure fig:fefl-center {fig=n20-fefl-center width=0.95}
The projection from the center of a square to its boundary. (a) A short curve that passes far from the center has a short image. (b) The same curve close to the center goes around half of the boundary.
:::

::: example ex:fefl-circle-grid (A circle on a grid)
Let $n = 2$ and $m = 1$, and take the grid of side $\varepsilon = \frac12$ with a vertex at $0$. Let $T$ be the unit circle with center $0$, run counterclockwise. Follow the arc in the first quadrant in @fig:fefl-deformation. In the square $[\frac12, 1] \times [0, \frac12]$ it passes to the right of the center. So its image runs up the right side to $(1, \frac12)$ and then along the upper side. In the square $[\frac12, 1]^2$ the center $(\frac34, \frac34)$ has the distance $1.06$ from $0$, so the arc passes on the other side. The image goes along the lower side to $(\frac12, \frac12)$ and up the left side. The quarter of the image has the corners $(1, 0), (1, \frac12), (\frac12, \frac12), (\frac12, 1), (0, 1)$.

So $\psi_\# T = P$ is a sum of $16$ edges with multiplicity $1$, and $\mathbf{M}(P) = 8$. This is $1.27$ times $\mathbf{M}(T) = 2\pi$. The polygon of $P$ has the area $3$. Here $R$ is $[\![D]\!]$ minus this polygon. Its mass is the area of the symmetric difference, $0.489$, and $S = 0$.
:::

::: figure fig:fefl-deformation {fig=n20-fefl-deformation width=0.95}
(a) The unit circle on the grid of side $\frac12$. The dots are the centers of the squares. (b) The image $P$ on the edges. The current $R$ lies in the regions between the two curves.
:::

## The theorem

::: theorem thm:fefl-deformation (Deformation theorem) {lean="none: Mathlib has no currents"}
Let $1 \le m \le n - 1$. There is a constant $c = c(n, m)$ with the following property. Let $T$ be a normal current of dimension $m$ on $\mathbb{R}^n$ with compact support, and let $\varepsilon > 0$. Then $T = P + \partial R + S$, where $P = \sum_F p_F [\![F]\!]$ is a finite sum over $m$-faces of the grid of side $\varepsilon$ with real numbers $p_F$, and $R$ and $S$ are normal currents of dimension $m + 1$ and $m$, with
$$ \mathbf{M}(P) \le c \, \mathbf{M}(T) , \quad \mathbf{M}(\partial P) \le c \, \mathbf{M}(\partial T) , \quad \mathbf{M}(R) \le c \, \varepsilon \, \mathbf{M}(T) , \quad \mathbf{M}(S) \le c \, \varepsilon \, \mathbf{M}(\partial T) . $$ {#eq:fefl-deformation}
The supports of $P$, $R$ and $S$ lie in the closed $2 \sqrt n \, \varepsilon$-neighborhood of $\operatorname{supp} T$. If $T$ is integral, then all $p_F$ are whole numbers, and $P$, $R$ and $S$ are integral.
:::

This is the **deformation theorem**. The number $\varepsilon$ is free, and the bound for $\mathbf{M}(P)$ does not depend on it. The proof has three steps: we choose a good position of the grid, we push $T$ with $\psi$, and we make the multiplicity constant on each face. The last step needs a fact about functions.

::: lemma lem:fefl-cube (Oscillation in a cube) {lean="none: Mathlib has no functions of bounded variation of several variables"}
Let $Q = (0, 1)^m$ and $u \in BV(Q)$. Then $\int_Q \int_Q |u(x) - u(y)| \, dx \, dy \le m \, |Du|(Q)$.
:::

::: proof
By @thm:fper-approximation it is enough to prove this for smooth $u$ with $\int_Q |\nabla u| \, dx < \infty$. Go from $x$ to $y$ in $m$ steps, and change one coordinate in each step. In step $i$ the other coordinates are fixed, and $u$ changes by at most the integral of $|\partial_i u|$ along the line. Integrate over $x$ and $y$. Step $i$ gives at most $\int_Q |\partial_i u| \, dx$.
:::

::: proof {of=thm:fefl-deformation}
The dilation $x \mapsto x / \varepsilon$ multiplies the mass of a $k$-dimensional current by $\varepsilon^{-k}$. So we may assume $\varepsilon = 1$.

*Step 1: the position.* Since $\lambda$ has the period $1$ in each coordinate, $\int_{[-1/2, 1/2]^n} \lambda(x - a)^{-m} \, da$ is the number in part 3 of @lem:fefl-retraction for each $x$. By Tonelli's theorem (@thm:fub-tonelli) the mean over $a$ of $\int \lambda(x - a)^{-m} \, d\lVert T \rVert$ is at most $c \, \mathbf{M}(T)$, and the same holds for $\partial T$. A function $\ge 0$ is larger than $3$ times its mean on at most a third of the $a$. So there is an $a$ for which $\ell(x) = \lambda(x - a)$ satisfies
$$ \int \ell^{-m} \, d\lVert T \rVert \le c \, \mathbf{M}(T) , \qquad \int \ell^{-m} \, d\lVert \partial T \rVert \le c \, \mathbf{M}(\partial T) . $$ {#eq:fefl-good-position}
In particular both measures of $\{\ell = 0\}$ are $0$. Fix this $a$ and let $\varphi(x) = \psi(x - a)$. This map has values in the $m$-skeleton, and $|\varphi(x) - x| \le \frac12 \sqrt n + |a| \le \sqrt n$.

*Step 2: the push.* The map $\varphi$ is not Lipschitz near $\{\ell = 0\}$, so we cut $T$ into layers. By @eq:curr-slicing with $L = 2$ there is for each $j \ge 0$ a number $r_j \in [2^{-j-1}, 2^{-j}]$ with
$$ \mathbf{M}(\langle T, \ell, r_j \rangle) \le 2^{j+2} \, \lVert T \rVert \big( \{ \ell \le 2^{-j} \} \big) , $$ {#eq:fefl-small-slice}
such that $T \llcorner \{\ell \le r_j\}$ and $(\partial T) \llcorner \{\ell \le r_j\}$ are normal. Let $A_0 = \{ \ell > r_0 \}$ and $A_j = \{ r_j < \ell \le r_{j-1} \}$ for $j \ge 1$. On $A_j$ we have $r_j \ge \frac14 \ell$, so $\varphi$ has the Lipschitz constant $\frac{2 \sqrt n}{r_j}$ on the closure of $A_j$, and $\frac{2 \sqrt n}{r_j} \le \frac{8 \sqrt n}{\ell}$ on $A_j$. By @prop:curr-lipschitz-image
$$ \sum_j \mathbf{M}( \varphi_\#(T \llcorner A_j) ) \le \sum_j c \int_{A_j} \ell^{-m} \, d\lVert T \rVert \le c \, \mathbf{M}(T) . $$ {#eq:fefl-layers}
For $\partial T$ the same holds with the exponent $m - 1$, and $\ell^{-(m-1)} \le \ell^{-m}$.

Let $T_J = T \llcorner \{ \ell > r_J \}$, the sum of the first $J + 1$ layers. By the definition of the slice, $\partial T_J = (\partial T) \llcorner \{ \ell > r_J \} - \langle T, \ell, r_J \rangle$. Let $h(t, x) = (1 - t) x + t \varphi(x)$. The homotopy formula @eq:curr-homotopy gives
$$ T_J = \varphi_\# T_J - \partial h_\#( [\![0, 1]\!] \times T_J ) - h_\#( [\![0, 1]\!] \times \partial T_J ) . $$ {#eq:fefl-push}
We let $J \to \infty$. The slice disappears: by @eq:fefl-small-slice and $2^J \le \frac{1}{r_J}$, both $\varphi_\#$ of it and the current that it sweeps out have mass at most
$$ c \, r_J^{-(m-1)} \, \mathbf{M}( \langle T, \ell, r_J \rangle ) \le c \, r_J^{-m} \, \lVert T \rVert \big( \{ \ell \le 2^{-J} \} \big) \le c \int_{ \{ \ell \le 2^{-J} \} } \ell^{-m} \, d\lVert T \rVert \to 0 , $$
because $\ell \le 2^{-J} \le 2 r_J$ on this set. All other parts of @eq:fefl-push converge in mass. For $\varphi_\# T_J$ this is @eq:fefl-layers. By @eq:curr-affine-homotopy the current that a layer $T \llcorner A_j$ or $(\partial T) \llcorner A_j$ sweeps out has at most $\sqrt n$ times the bound for its image. So
$$ T = P_0 + \partial R + S_0 , \quad \mathbf{M}(P_0) + \mathbf{M}(R) \le c \, \mathbf{M}(T) , \quad \mathbf{M}(\partial P_0) + \mathbf{M}(S_0) \le c \, \mathbf{M}(\partial T) , $$ {#eq:fefl-first-form}
where $P_0 = \lim \varphi_\# T_J$ has its support in the $m$-skeleton. The bound for $\partial P_0 = \lim \varphi_\# \partial T_J$ comes from the layers of $\partial T$.

*Step 3: constant multiplicity.* Let $F$ be an $m$-face with the relative interior $F^\circ$, let $V$ be its plane, and let $\pi$ be the orthogonal projection to $V$. Let $\zeta$ be a smooth function whose compact support meets the $m$-skeleton only in $F^\circ$. Then $P_0 \llcorner \zeta$ is normal, and the maps $\pi$ and $x \mapsto x$ agree on its support. By @prop:curr-lipschitz-image, $\pi_\#(P_0 \llcorner \zeta) = P_0 \llcorner \zeta$. So near $F^\circ$ the current $P_0$ is a current in the plane $V$. By @thm:curr-top-dimension it is $[\![F]\!] \llcorner u_F$ there, with $u_F \in BV(F^\circ)$ and $|Du_F| = \lVert \partial P_0 \rVert$ on $F^\circ$. The $(m-1)$-skeleton has the measure $\mathcal{H}^m = 0$, so it adds nothing (@thm:curr-absolute). So $P_0 = \sum_F [\![F]\!] \llcorner u_F$.

By @lem:fefl-cube the mean over $y \in F$ of $\int_F |u_F(x) - u_F(y)| \, dx$ is at most $m \, |Du_F|(F^\circ)$. The mean of $|u_F(y)|$ is $\int_F |u_F| \, dx$. So there is a point $y \in F$ for which both numbers are at most $3$ times their means. We put $p_F = u_F(y)$, and $p_F = 0$ if $u_F = 0$. Then
$$ |p_F| \le 3 \int_F |u_F| \, dx , \qquad \int_F |u_F - p_F| \, dx \le 3m \, |Du_F|(F^\circ) . $$ {#eq:fefl-face-value}
Let $P = \sum_F p_F [\![F]\!]$ and $S = S_0 + (P_0 - P)$. Summing over $F$ gives $\mathbf{M}(P) \le 3 \, \mathbf{M}(P_0)$ and $\mathbf{M}(P_0 - P) \le 3m \, \mathbf{M}(\partial P_0)$. So the bounds for $P$, $R$ and $S$ hold.

*The boundary of $P$.* Write $\partial P = \sum_G q_G [\![G]\!]$ over $(m-1)$-faces. Let $B_G$ be the ball of radius $\frac14$ around the center of $G$, and let $dx^G$ be the product of the $dx^i$ for the axes of $G$. Take $\zeta \in C_c^\infty(B_G)$ with $\int_G \zeta = 1$ and $\omega = \zeta \, dx^G$, with the same shape of $\zeta$ for all $G$. The ball meets only those faces that contain $G$. So
$$ |q_G| = |\partial P(\omega)| = |\partial P_0(\omega) - (P_0 - P)(d\omega)| \le c \, \lVert \partial P_0 \rVert (B_G) + c \sum_{F \supset G} |Du_F|(F^\circ) . $$
The balls are disjoint, and each $F$ contains $2m$ faces $G$. The sum over $G$ is $\mathbf{M}(\partial P) \le c \, \mathbf{M}(\partial P_0) \le c \, \mathbf{M}(\partial T)$. So $P$ is normal, and then $\partial S = \partial T - \partial P$ and $\partial R = T - P - S$ have finite mass.

*Supports.* Points move by at most $\sqrt n$, and a face has at most the diameter $\sqrt n$.

*Integral currents.* Let $T$ be integral. The layers $T \llcorner A_j$ and $(\partial T) \llcorner A_j$ are rectifiable and normal, so their images and the currents that they sweep out are rectifiable (@prop:curr-rectifiable-image). The sums converge in mass, with supports in one compact set, so $P_0$, $R$ and $S_0$ are rectifiable. Then the values of $u_F$ are whole almost everywhere, and we choose $y$ with $u_F(y) \in \mathbb{Z}$. So $P$ is an integral current, $S$ is rectifiable, and $\partial S = \partial T - \partial P$ and $\partial R = T - P - S$ are rectifiable too.
:::

For $m = n$ no push is needed. Step 3 with $P_0 = T$ gives $T = P + S$ with $R = 0$ and the same bounds. For $m = 0$ let $T$ be a finite sum of points with real multiplicities. Move each point along a segment to a nearest vertex. Then $T = P + \partial R$ with $\mathbf{M}(P) \le \mathbf{M}(T)$ and $\mathbf{M}(R) \le \sqrt n \, \varepsilon \, \mathbf{M}(T)$.

::: pitfall pit:fefl-close
The theorem does not say that $P$ is close to $T$ in mass. For the circle of @ex:fefl-circle-grid the push gives the mass $8$ on each grid of side $\frac1N$, not $2\pi$, because edges have only two directions. The difference $T - P$ is small in the flat norm only: $\mathbf{F}(T - P) \le c \, \varepsilon \, (\mathbf{M}(T) + \mathbf{M}(\partial T))$.
:::

::: check chk:fefl-deformation
1. Let $n = 3$ and $m = 2$. Compute $\lambda(x)$ and $\psi(x)$ for $x = (0.6, 0.7, 0.9)$. On which face does $\psi(x)$ lie?
2. In dimension $m$ the proof uses that $\lambda^{-m}$ is integrable. Why is $\lambda^{-(m+1)}$ not integrable over the unit cube?
3. What does the theorem say about $S$ if $\partial T = 0$? What does it say about $P$ if $\mathbf{M}(T)$ is small compared to $\varepsilon^m$ and $T$ is integral?
:::
