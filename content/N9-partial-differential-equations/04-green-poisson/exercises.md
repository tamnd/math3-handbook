---
title: Exercises
---

::: exercise exr:pgn-harmonic {level=1}
Compute $\partial_j \partial_i \Phi(x)$ for $x \ne 0$ from @eq:pgn-gradient, and show that $\Delta \Phi = 0$ there.
:::

::: exercise exr:pgn-cube-flux {level=1}
Show that the flux of $\nabla\Phi$ out of the sphere $\partial B(0, r)$ is $-1$. Then find its flux out of the cube $(-1, 1)^3$ in $\mathbb{R}^3$, and out of one face of the cube.
:::

::: exercise exr:pgn-quarter-plane {level=1}
1. Show that $G$ in @eq:pgn-quarter-plane is $0$ on both axes.
2. The side $x_2 = 0$ of the quarter-plane has the temperature $1$, and the side $x_1 = 0$ has the temperature $0$. Find a bounded harmonic function with these boundary values, and its value at $(\sqrt3, 1)$.
:::

::: exercise exr:pgn-center {level=1}
Find the Poisson kernel $K(0, y)$ of the ball $B(0, r)$ at its center. Which property of harmonic functions does Poisson's formula give at $x = 0$? For which $x$ is $K(x, y)$ the same for all $y$ on the sphere?
:::

::: exercise exr:pgn-shell {level=2}
A shell $a < |x| < b$ in $\mathbb{R}^3$ has the density $1$. Find its Newtonian potential in the three regions $|x| \le a$, $a \le |x| \le b$ and $|x| \ge b$. Where is the field $0$, and where is it strongest?
:::

::: exercise exr:pgn-symmetry {level=2}
Prove @prop:pgn-symmetry.

1. For part 2, remove a small ball around $x$ on which $G(x, \cdot) > 0$, and use the maximum principle.
2. For part 3, apply @eq:pgn-green-second to $v = G(x, \cdot)$ and $w = G(y, \cdot)$ on $U$ without small balls around $x$ and $y$.
:::

::: exercise exr:pgn-harnack-three {level=2}
Let $u \ge 0$ be harmonic on $B(0, 1) \subset \mathbb{R}^3$. Show from Poisson's formula that $\frac29 u(0) \le u(x) \le 6 u(0)$ for $|x| = \frac12$. Give one function $u$ for which both bounds are attained, and compute it at both points.
:::

::: exercise exr:pgn-half-ball {level=2}
Let $B^+$ be the part $x_n > 0$ of the unit ball. Let $u$ be continuous on $\bar B^+$, harmonic on $B^+$, and $0$ for $x_n = 0$.

1. Extend the values of $u$ on the round part to an odd function $g$ on the sphere. Show with Poisson's integral of $g$ that $u$ extends to a harmonic function on the ball.
2. Suppose that also $\partial_n u = 0$ for $x_n = 0$. Show that $u = 0$.
:::

::: exercise exr:pgn-half-ball-green {level=2}
Find the Green's function of the half-ball $B^+$ in $\mathbb{R}^3$ by images. Where do the charges lie, and how large are they?
:::

::: exercise exr:pgn-kelvin {level=3}
Prove @prop:pgn-kelvin. Let $\sigma(x) = \frac{x}{|x|^2}$. Compute the matrix $J$ of the first derivatives of $\sigma$, and $J J^{\mathsf T}$ and $\Delta \sigma$. Then compute $\Delta(|x|^{2-n} \, u(\sigma(x)))$ by the product rule.
:::

::: exercise exr:pgn-half-space {level=3}
Prove @prop:pgn-half-space. Use that $P(x, y)$ is a constant times $\partial_n \Phi(x - y)$.
:::

::: exercise exr:pgn-exterior-ball {level=3}
Let $g$ be continuous on the unit sphere of $\mathbb{R}^3$.

1. Show that there is at most one harmonic function $u$ on $|x| > 1$ with the boundary values $g$ and $u(x) \to 0$ as $|x| \to \infty$.
2. Construct it with the Kelvin transform, and derive @eq:pgn-exterior for $n = 3$ and $r = 1$.
3. Find the limit of $|x| \, u(x)$ as $|x| \to \infty$.
:::

::: exercise exr:pgn-punctured-disc {level=3}
1. Show that no function is continuous on the closed unit disc, harmonic for $0 < |x| < 1$, equal to $0$ on the circle and equal to $1$ at the center.
2. Replace the center by the small disc $|x| \le \delta$, held at $1$. Find the solution for $\delta < |x| < 1$. What is its value at $|x| = \frac12$ for $\delta = 10^{-6}$?
:::

::: exercise exr:pgn-exterior-cone {level=3}
Let $U \subset \mathbb{R}^2$ be bounded and open with $0 \in \partial U$. Use polar coordinates with $-\pi < \theta \le \pi$.

1. Suppose that for some $\rho, \alpha > 0$ the set $U$ contains no point with $r < \rho$ and $|\theta| > \pi - \alpha$. Show that $r^s \cos(s\theta)$ is a barrier near $0$ for a suitable $s$. So $0$ is regular.
2. Show that it is enough that $U$ contains no point of a segment that ends at $0$.
:::

::: exercise exr:pgn-green-essay {level=4 source=green1828}
Green worked in space with the potential $\frac{1}{|x - y|}$ of a unit charge. His function is $4\pi G$ in our notation. He took its existence from physics: a grounded conductor around a charge takes up a charge that makes the potential $0$.

1. Let $\partial U$ be smooth, and let $h_x$ be of class $C^2$ on an open set around $\bar U$. The charge on the wall has the density $\partial_\nu G(x, y)$ at $y$. Show that it is nowhere positive, and that the total charge is $-1$.
2. Write @eq:pgn-green-solution for harmonic $u$ with Green's function. What does it say about the charge on the wall?
3. Show that the punctured ball $0 < |y| < 1$ has no Green's function in the sense of @def:pgn-green. So the argument from physics needs a condition on the wall.
:::

::: exercise exr:pgn-perron-1923 {level=4 source=perron1923}
Perron's method can also start from above. For bounded open $U$ and continuous $g$ on $\partial U$, let $\bar u_g$ be the infimum of all functions $w$ that are continuous on $\bar U$ and superharmonic on $U$ with $w \ge g$ on $\partial U$.

1. Show that $\bar u_g = -u_{-g}$, that $\bar u_g$ is harmonic, and that $u_g \le \bar u_g$.
2. Show that $u_g = \bar u_g$ if all boundary points are regular.
3. Show that $u_g = \bar u_g$ also in @ex:pgn-punctured-ball.
:::

::: exercise exr:pgn-ellipsoid-square {level=2 compute=true}
Let $U$ be the ellipsoid with the center $0$ and the semi-axes $1$, $0.8$ and $0.6$, and let $g(x) = x_1^2$. Use @alg:pgn-charges with $k = 25, 50, 100, 200$ charges on the ellipsoid that is $s = 1.5, 2, 3, 4$ times as large. Record the largest error on the boundary. Then find the exact solution in the form $x_1^2 + c \, q(x)$ with a polynomial $q$ that is $0$ on $\partial U$, and record the largest error inside.
:::

::: exercise exr:pgn-lean-radial {level=1 lean=true}
In Lean with Mathlib, prove that $w(r) = \frac1r$ satisfies $w'' + \frac2r w' = 0$ for $r > 0$. This is the equation of the radial harmonic functions in $\mathbb{R}^3$.
:::

## Talk about it

- The Green's function is symmetric: a source at $x$ warms $y$ as much as a source at $y$ warms $x$. Is this plausible for a point in a narrow corner? What would you tell someone who does not believe it?
- A computer can solve the Dirichlet problem for almost every region. What is Poisson's formula still good for?
- Teach the method of images to someone with a mirror and a lamp. What does the mirror show correctly, and where does the picture fail?
- Project: extend the program to a cube, and place charges outside its corners and edges. How does the error on the boundary change, and where is it largest?
