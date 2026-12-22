---
title: Exercises
---

::: exercise exr:phj-square-hamiltonian {level=1}
Find the characteristics of $u_t + (u_x)^2 = 0$ with $u(x, 0) = g(x)$, and the value of $u$ along them. Solve the problem for $g(x) = x^2$ and check the solution.
:::

::: exercise exr:phj-quartic {level=1}
Let $n = 1$ and $H(p) = \frac{p^4}{4}$. Find $L$, and check by a second maximum that $H$ comes back.
:::

::: exercise exr:phj-outside-disc {level=1}
Solve $|\nabla u| = 1$ for $|x| > 1$ in the plane with $u = 0$ on the unit circle by characteristics. How many solutions of class $C^2$ on the closed set $|x| \ge 1$ are there?
:::

::: exercise exr:phj-parabola-data {level=1}
Let $H(p) = \frac12 p^2$ and $g(x) = x^2$. Show that the Hopf-Lax formula gives $u = \frac{x^2}{1 + 2t}$, although $g$ is not Lipschitz. Check the equation.
:::

::: exercise exr:phj-exponential {level=2}
Solve $u_x^2 + u_y^2 = u^2$ near the $x$ axis with $u(x, 0) = 1$. How many solutions are there? Explain the result with $v = \log u$.
:::

::: exercise exr:phj-clairaut-plane {level=2}
Let $f \in C^2(\mathbb{R}^2)$ and consider $u = xu_x + yu_y + f(u_x, u_y)$.

1. Show that the planes $u = ax + by + f(a, b)$ are solutions.
2. Find their envelope for $f(a, b) = -\frac12 (a^2 + b^2)$ and for $f(a, b) = \sqrt{1 + a^2 + b^2}$.
:::

::: exercise exr:phj-smooth-duality {level=2}
Prove @prop:phj-duality in a second way for $H \in C^2(\mathbb{R}^n)$ that is superlinear with $w \cdot D^2H(p)w > 0$ for all $p$ and all $w \ne 0$. Show that $DH$ is a bijection of $\mathbb{R}^n$ with a $C^1$ inverse $P$, that $DL = P$, and that part 3 follows. How are $D^2L$ and $D^2H$ related?
:::

::: exercise exr:phj-ellipse {level=2}
Find the focal curve of the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ with $a > b > 0$, for the normals that point inward. Where and at which distance is the first focal point? Compare with @fig:phj-opening.
:::

::: exercise exr:phj-lipschitz-slope {level=2}
Let $u$ and $u_1$ be the Hopf-Lax solutions for the same $H$ and the Lipschitz data $g$ and $g_1$.

1. Show that $g \le g_1$ implies $u \le u_1$.
2. Let $H(p) = \frac12 |p|^2$, and let $g$ have the Lipschitz constant $K$. Show that each minimum point $y$ satisfies $|x - y| \le Kt$. Compare $y$ with $y + \lambda(x - y)$ for small $\lambda > 0$.
:::

::: exercise exr:phj-steps {level=3}
1. Show with @eq:phj-steps that $u(x, t)$ is the minimum of $\sum_{k=1}^m \frac tm L\big( \frac{m}{t} (y_k - y_{k-1}) \big) + g(y_0)$ over all $y_0, \dots, y_{m-1}$, with $y_m = x$.
2. Now let $n = 1$, $L(q) = (q^2 - 1)^2$, which is not convex, and $g(x) = 2|x|$. Define $u$ by @eq:phj-hopf-lax with this $L$. Show that $u(0, 1) = 1$, but that two steps of length $\frac12$ give the value $0$. Explain the path of the two steps.
:::

::: exercise exr:phj-stability {level=3}
Let $u$ and $v$ be the Hopf-Lax solutions for the Lipschitz data $g$ and $g_1$, with the same convex and superlinear $H$. Show that $\sup |u - v| \le \sup |g - g_1|$. Then name data, a class of solutions and two distances for which @thm:phj-unique makes @eq:phj-cauchy a well-posed problem.
:::

::: exercise exr:phj-semiconcave-data {level=3}
Let $H$ be convex and superlinear, and let $g$ be Lipschitz and semiconcave with the constant $C$. Prove that $u(\cdot, t)$ is semiconcave with the same constant $C$ for every $t > 0$.
:::

::: exercise exr:phj-oscillator {level=3}
Let $n = 1$ and $H(p, x) = \frac12 (p^2 + x^2)$. Solve @eq:phj-hamilton, and find the solution of $u_t + H(u_x, x) = 0$ with $u(x, 0) = 0$ for $0 \le t < \frac\pi2$. What happens at $t = \frac\pi2$?
:::

::: exercise exr:phj-many-solutions {level=3}
Consider $u_t + (u_x)^2 = 0$ with $u(x, 0) = 0$.

1. For each $m > 0$ find a Lipschitz solution almost everywhere with the slopes $0$, $m$ and $-m$.
2. Show that every Lipschitz solution almost everywhere satisfies $u \le 0$.
:::

::: exercise exr:phj-hamilton1828 {level=4 source=hamilton1828}
Hamilton's memoir of 1828 starts from rays that leave a mirror. Let $\nu$ be a $C^1$ field of unit vectors on an open ball $U \subseteq \mathbb{R}^3$, the directions of a family of rays.

1. Show that $\nu = \nabla V$ for some $V \in C^2(U)$ if and only if the matrix $D\nu$ is symmetric. Show that then $|\nabla V| = 1$, and that the lines in the direction $\nu(x)$ through $x$ are the characteristics.
2. Let all rays leave one point $O$, and let a smooth mirror $S$ reflect them. Let $V(x)$ be the length of the path from $O$ to $S$ to $x$. Show that $\nabla V$ is the direction of the reflected ray at $x$, where $V$ is of class $C^1$. The law of reflection says that $e - e'$ is normal to $S$ for the directions $e$ and $e'$ before and after the reflection.
3. Read the beginning of the memoir. How does Hamilton state this result?
:::

::: exercise exr:phj-hopf1965 {level=4 source=hopf1965}
Hopf builds solutions from planes. Let $H$ be convex and superlinear, let $g$ be convex, Lipschitz and of class $C^1$, and let $G(p) = \sup_y (p \cdot y - g(y))$, which may be $\infty$.

1. Check that $p \cdot x - G(p) - tH(p)$ solves the equation for each $p$ with $G(p) < \infty$.
2. Show that the Hopf-Lax solution is $u(x, t) = \max_p \big( p \cdot x - G(p) - tH(p) \big)$.
3. The right side has a meaning for every continuous $H$ if $g$ is convex and Lipschitz. Find out in Hopf's paper what he proves about it.
:::

::: exercise exr:phj-points {level=2 compute=true}
Compute the distance to the three points $(0.2, 0.3)$, $(0.8, 0.4)$, $(0.4, 0.9)$ on the unit square with @alg:phj-sweeping, for $h = \frac{1}{20}, \frac{1}{40}, \frac{1}{80}, \frac{1}{160}$. Compare with the exact distance. How do the error and the number of rounds behave? Where is the error largest?
:::

::: exercise exr:phj-lean {level=2 lean=true}
In Lean with Mathlib, prove Young's inequality $p \cdot q \le \frac12 |p|^2 + \frac12 |q|^2$ for vectors in a real inner product space.
:::

## Talk about it

- The fire of the opening takes the shortest path. Light is said to take the fastest path. Find Snell's law from a minimum over the point where the ray crosses the line.
- A friend says that two solutions that agree with the equation at almost every point should be equal. Use @fig:phj-two-solutions to discuss what goes wrong.
- Explain the Hopf-Lax formula to someone who plans deliveries: many depots $y$ with a waiting time $g(y)$, and a cost for speed.
- Project: photograph the bright curve that a lamp makes in a cup or in a ring. Compute the focal curve of a circle for parallel rays, and compare.
