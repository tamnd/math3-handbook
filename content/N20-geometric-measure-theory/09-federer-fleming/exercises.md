---
title: Exercises
---

$S$ is the unit circle and $D$ the closed unit disc in the plane, with the usual orientation. "Filling" means an integral current with compact support and the given boundary.

::: exercise exr:fefl-short {level=1}
For $k \ge 1$ let $T_k = \sum_{j=1}^k [\![(0, \frac jk), (\frac1k, \frac jk)]\!]$.

1. Compute $\mathbf{M}(T_k)$ and $\mathbf{M}(\partial T_k)$.
2. Find the weak limit $T$. On which set does it live, and what is $\vec{T}$?
3. Is $T$ rectifiable? Which bound of @thm:fefl-closure fails?
:::

::: exercise exr:fefl-triangle {level=1}
Let $\Delta$ be a triangle of area $a$ in the plane $x_3 = 0$ of $\mathbb{R}^3$, and let $T$ be a filling of $\partial [\![\Delta]\!]$.

1. Show that $\mathbf{M}(T) \ge a$.
2. Show that $\mathbf{M}(T) > a$ if $\operatorname{supp} T$ is not in the plane. Look at $T \llcorner x_3^2$.
:::

::: exercise exr:fefl-segment {level=1}
Let $p \ne q$ in $\mathbb{R}^n$. Find a calibration for which $[\![p, q]\!]$ is calibrated. Which forms with constant coefficients have this property?
:::

::: exercise exr:fefl-polygon {level=1}
Let $P_k$ be the regular polygon with $k$ corners on $S$, with the orientation of $S$. Show that $\mathbf{F}_{\mathbb{Z}}([\![S]\!] - [\![P_k]\!]) \to 0$. Compute the upper bound and $\mathbf{M}([\![S]\!] - [\![P_k]\!])$ for $k = 6$.
:::

::: exercise exr:fefl-curve-grid {level=2}
Let $T$ be a curve of length $\ell$ in the plane from $a$ to $b$, and take a grid of squares of side $\varepsilon$. Prove @thm:fefl-deformation for $T$ by hand. Cut the curve into pieces of length at most $\varepsilon$, move each cutting point to a nearest corner of the grid, and join these corners along edges. Find explicit bounds for $\mathbf{M}(P)$, $\mathbf{M}(R)$ and $\mathbf{M}(S)$ in $T = P + \partial R + S$.
:::

::: exercise exr:fefl-centers {level=2}
Let $u$ be uniform in the cube $[-\frac12, \frac12]^n$ and $\lambda = 2 \max_i |u_i|$. This is the number $\lambda$ of @eq:fefl-retraction for $m = n - 1$.

1. Show that for $n = 2$ the mean of $\frac1\lambda$ is $2$.
2. Show that the mean of $\lambda^{-(n-1)}$ is $n$.
3. What is the mean of $\lambda^{-n}$? What does this say about pushing a current of dimension $n$ to the boundary of the cube?
:::

::: exercise exr:fefl-dust {level=2}
Let $T_k$ be the sum of the $k^2$ segments of length $k^{-2}$ that start at the points $(\frac ik, \frac jk)$ with $1 \le i, j \le k$ and run in the direction $e_1$. Compute $\mathbf{M}(T_k)$ and $\mathbf{M}(\partial T_k)$, and find the weak limit. Why does this not contradict @thm:fefl-closure?
:::

::: exercise exr:fefl-annulus {level=2}
Let $S_1$ and $S_2$ be the circles of radius $1$ and $2$ around $0$ in the plane $x_3 = 0$ of $\mathbb{R}^3$, both counterclockwise.

1. Find the filling of $[\![S_2]\!] - [\![S_1]\!]$ of least mass, and show that it is the only one. Its support has a hole.
2. Do the same for $[\![S_2]\!] + [\![S_1]\!]$.
:::

::: exercise exr:fefl-hull {level=2}
Let $T$ be mass-minimizing of dimension $m \ge 1$, and let $C$ be the convex hull of $\operatorname{supp} \partial T$. Suppose that $\operatorname{supp} T \not\subset C$.

1. Find a unit vector $e$ and a number $a$ such that $f(x) = \langle e, x \rangle - a$ is at most $0$ on $C$ and $\lVert T \rVert(\{f > 0\}) > 0$.
2. Let $p(x) = x - \max(f(x), 0) \, e$. Compare $\mathbf{M}(p_\# T)$ with $\mathbf{M}(T)$, and show that $\nabla^E f = 0$ almost everywhere on $E \cap \{f > 0\}$.
3. Use the slices of $T$ by $f$ to find a filling with less mass. What follows?
:::

::: exercise exr:fefl-catenoid {level=2 compute=true}
Make a table of $c$ and of the area @eq:fefl-catenoid for $h = 0.5, 1, 1.1, 1.2, 1.3$, with the larger solution $c$ of $c \cosh \frac{h}{2c} = 1$. Find the distance at which the catenoid and the two discs have equal areas, and the largest distance for which a solution exists.
:::

::: exercise exr:fefl-omega {level=2}
1. Compute $\frac12 \Omega^2$ in $\mathbb{C}^2$ and in $\mathbb{C}^3$. Find the Euclidean norm of the second form and compare it with the comass.
2. Compute its value in $\mathbb{C}^3$ on the plane spanned by $\partial_{x_1}, \partial_{y_1}, \partial_{x_2}, \cos \alpha \, \partial_{y_2} + \sin \alpha \, \partial_{x_3}$.
:::

::: exercise exr:fefl-lines {level=2}
Let $D_1 = \{(z, 0) : |z| \le 1\}$ and $D_2 = \{(0, w) : |w| \le 1\}$ in $\mathbb{C}^2$ with their natural orientations. Show that $[\![D_1]\!] + [\![D_2]\!]$ and $[\![D_1]\!] - [\![D_2]\!]$ are mass-minimizing. Is the support a surface near $0$?
:::

::: exercise exr:fefl-code {level=2 compute=true}
Let $c$ be the sum of the three faces of a cube of side $2$ that meet at one corner, with their orientation in the boundary of the cube. Compute the least mass of $c + Dy$ with the program. Then prove the value by hand with three projections.
:::

::: exercise exr:fefl-unimodular {level=2}
Let $D$ be a matrix with entries $0$, $1$ and $-1$ that has in each row at most one $1$ and at most one $-1$. Show that $D$ is totally unimodular. Show that then $Ax = b$ has a whole solution for each nonsingular square block $A$ and each whole $b$.
:::

::: exercise exr:fefl-closure-one {level=3}
Prove @thm:fefl-closure for $m = 1$ with curves and without slices.

1. Show that a grid chain $P$ of dimension $1$ with whole multiplicities is a sum of at most $\frac12 \mathbf{M}(\partial P)$ paths and of closed paths. All lengths together are to be $\mathbf{M}(P)$.
2. Replace $T_j$ by grid chains with @thm:fefl-deformation. Number the closed paths of the $j$th chain by falling length, and take limits of each path with the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli).
3. Show that the contribution of the closed paths after the first $N$ to a form $\omega$ goes to $0$ for $N \to \infty$, uniformly in $j$.
:::

::: exercise exr:fefl-two-fillings {level=3}
For $h > 0$ let $S_h$ be the cycle of @ex:fefl-circles with opposite orientations.

1. Let $T$ be a filling of $S_h$ of least mass with $\mathbf{M}(T) < 2\pi$. Show that $\langle T, x_3, t \rangle \ne 0$ for almost every $t \in (0, h)$.
2. Let $g(s) = \lVert T \rVert( \{ |x_3 - \frac h2| < s \} )$. Show with @thm:fefl-isoperimetric that $g(s) \ge \delta s^2$ for $0 < s < \frac h2$, with a constant $\delta > 0$ that does not depend on $h$ and $T$.
3. Show that there is a smallest $h$ for which the two discs have least mass. Show that for this $h$ the cycle $S_h$ has two different fillings of least mass.
:::

::: exercise exr:fefl-lean {level=3 lean=true}
Let $A$ be a square matrix of whole numbers that is totally unimodular and has a determinant other than $0$. Prove in Lean that all entries of $A^{-1}$ are $0$, $1$ or $-1$. Use `Matrix.IsTotallyUnimodular`.
:::

::: exercise exr:fefl-lagrangian {level=4 source=harveylawson1982}
In $\mathbb{C}^m = \mathbb{R}^{2m}$ let $\phi$ be the real part of $dz_1 \wedge \dots \wedge dz_m$. Show that $\phi$ is a calibration. Show that an oriented $m$-plane $V$ has the value $1$ if and only if $V = U(\mathbb{R}^m)$ with its orientation, for a unitary matrix $U$ with determinant $1$.
:::

## Talk about it

1. A soap film, a paper model and an integral current can have the same boundary. What does each of them count as area?
2. A calibration proves a minimum with one form. Where have you seen other proofs of this kind, for flows, cuts or prices?
3. Why do whole numbers help in a limit, although real numbers are easier to handle on a computer?

Project: choose a closed path on the edges of a cube of side $3$. Find its best filling with the program, print the form $w$, and draw both. Then dip a wire model of the path into soap water and compare.
