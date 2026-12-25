---
title: Exercises
---

All varifolds have the dimension $m$ in an open set $U \subset \mathbb{R}^n$, unless the exercise says something else.

::: exercise exr:vrfd-position {level=1}
Find $\operatorname{div}_S X$ for the field $X(y) = y$, and for $X(y) = Ay$ with a matrix $A$.
:::

::: exercise exr:vrfd-segment {level=1}
Prove @eq:vrfd-segment from @eq:vrfd-delta, without @prop:vrfd-smooth.
:::

::: exercise exr:vrfd-five-rays {level=1}
Five rays from $0$ in the plane have the directions $e_1$, $\pm e_2$ and $\frac{1}{\sqrt2}(-1, \pm 1)$. The last four have the weight $1$. Which weight must the first ray have, if the varifold is stationary? What is its density at $0$?
:::

::: exercise exr:vrfd-cone-density {level=1}
Let $M \subset \mathbb{R}^3$ be the cone $\{ x_3 = |x| \cos \beta \}$ with the half-opening $\beta \in (0, 90°)$. Find the density of $\mathbf{v}(M)$ at $0$. Is $\mathbf{v}(M)$ stationary?
:::

::: exercise exr:vrfd-line {level=2}
Let $m = n = 1$ and let $V$ be a stationary varifold in the interval $U$. Show that $V = 0$ or $V = \mathbf{v}(U, c)$ with a constant $c > 0$.
:::

::: exercise exr:vrfd-far-line {level=2}
Let $V$ be a line in $\mathbb{R}^2$ at the distance $d > 0$ from $x$. Compute both sides of the exact formula in @thm:vrfd-monotonicity for $\rho < d < \sigma$.
:::

::: exercise exr:vrfd-no-compact {level=2}
Show that a stationary varifold $V \ne 0$ in $\mathbb{R}^n$ does not have compact support.
:::

::: exercise exr:vrfd-hull {level=2}
Let $V$ be a varifold in $\mathbb{R}^n$ with compact support $M$, and let $K$ be a compact set such that $V$ is stationary in $\mathbb{R}^n \setminus K$. Show that $M$ lies in the convex hull of $K$. Use that this hull is the intersection of all closed balls that contain $K$.
:::

::: exercise exr:vrfd-sphere {level=2}
Find $\vec H$ for the sphere of radius $R$ in $\mathbb{R}^n$ from @eq:vrfd-smooth-curvature. Check the constant with the field $X(y) = y$.
:::

::: exercise exr:vrfd-many-planes {level=2}
For $k \ge 1$ let $V_k$ be the sum of the planes $\{ x_3 = \frac ik \}$ in $\mathbb{R}^3$, $1 \le i \le k$, each with the multiplicity $\frac1k$. Find the limit $V$. Is it stationary, and is it rectifiable? Why does this not contradict @thm:vrfd-rectifiability and @thm:vrfd-integral-compactness?
:::

::: exercise exr:vrfd-union {level=2}
Show that the sum of two stationary varifolds is stationary. Let $\mathbf{v}(M_1)$ and $\mathbf{v}(M_2)$ be stationary. Is $\mathbf{v}(M_1 \cup M_2)$ stationary? Give a proof or an example.
:::

::: exercise exr:vrfd-minimal-equation {level=2}
Let $u$ be a $C^2$ function on a ball $B(0, r) \subset \mathbb{R}^m$ with $\operatorname{div} \frac{\nabla u}{W} = 0$, where $W = \sqrt{1 + |\nabla u|^2}$. Show that for $\varphi \in C_c^1(B(0, r))$ and every number $c$
$$ \int \varphi^2 \frac{|\nabla u|^2}{W} \, dx \le 4 \int |\nabla \varphi|^2 \, \frac{(u - c)^2}{W} \, dx . $$
:::

::: exercise exr:vrfd-best-plane {level=2}
Let $Q = \int_{B(x, r) \times \mathbf{G}(n, m)} P_S \, dV$. Show that $E(x, r, T)$ is least when $T$ is spanned by eigenvectors for the $m$ largest eigenvalues of $Q$. Compute the least excess for three segments from $x$ with angles of $120°$.
:::

::: exercise exr:vrfd-rectangle {level=2 compute=true}
The four corners of a rectangle have the width $w$ and the height $1$. Use @alg:vrfd-gradient with both lists of cells from @fig:vrfd-network. Find the lengths for $w = 1.5$. For which $w$ do both networks exist, and which one is shorter?
:::

::: exercise exr:vrfd-isoperimetric {level=3}
Let $M$ be a compact $C^2$ submanifold with boundary, $M \subset \overline{B}(0, R)$, with $\vec H = 0$ and $\partial M \subset \partial B(0, R)$. Let $A = \mathcal{H}^m(M)$ and $L = \mathcal{H}^{m-1}(\partial M)$.

1. Show that $A \le \frac Rm L$. When does equality hold?
2. Let $0 \in M$. Show that $L \ge m \, \omega_m^{1/m} A^{(m-1)/m}$, the isoperimetric inequality of the $m$-dimensional ball.
:::

::: exercise exr:vrfd-lean {level=3 lean=true}
Let $u, v, w$ be unit vectors in a real inner product space with $u + v + w = 0$. Prove in Lean that $u \cdot v = -\frac12$. So the angle is $120°$.
:::

::: exercise exr:vrfd-density-limit {level=3}
Let $V_j \to V$ in $U$, all with mean curvature bounded by $\Lambda$, and let $x_j \to x$ in $U$. Show that $\limsup_j \Theta^m(\lVert V_j \rVert, x_j) \le \Theta^m(\lVert V \rVert, x)$. Give an example with a strict inequality.
:::

::: exercise exr:vrfd-harmonic-decay {level=4 source=simon1983a}
Let $h$ be harmonic in a neighborhood of the closed unit ball of $\mathbb{R}^m$, and $l(z) = h(0) + \nabla h(0) \cdot z$. Show that for $0 < \theta < 1$
$$ \theta^{-m} \int_{B(0, \theta)} |\nabla h - \nabla l|^2 \, dz \le \theta^2 \int_{B(0, 1)} |\nabla h - \nabla l|^2 \, dz , $$ {#eq:vrfd-best-decay}
and that equality holds exactly for polynomials $h$ of degree at most $2$. What does this say about the exponent in @thm:vrfd-decay?
:::

## Talk about it

1. A set of finite perimeter, a current and a varifold can all describe a soap bubble. What does each of them forget?
2. The constant $\delta$ in @thm:vrfd-allard comes from proofs by contradiction. Can a computer use the theorem to check that a given surface is smooth?
3. Balance is a condition of first order. Which pictures of this chapter are in balance and do not have least length?

Project: bend wire frames, for example a cube and a prism, and dip them into soap water. Take photos of the edges where three films meet, and measure the angles. Then build one frame as a list of triangles, and let @alg:vrfd-gradient find the film.
