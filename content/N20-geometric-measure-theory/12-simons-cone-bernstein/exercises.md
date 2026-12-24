---
title: Exercises
---

Hypersurfaces are of class $C^\infty$ with a unit normal field, as in Section 12.2, and $r$ is the distance from $0$.

::: exercise exr:scon-torus-cone {level=1}
Find the area of the part of the cone $\{ \lvert x \rvert = \lvert y \rvert \} \subset \mathbb{R}^2 \times \mathbb{R}^2$ in the unit ball.
:::

::: exercise exr:scon-cylinder-sphere {level=1}
Find $H$ and $\lvert A \rvert^2$ for the sphere of radius $R$ in $\mathbb{R}^n$ and for the cylinder $S^p \times \mathbb{R}^{q}$ with a sphere of radius $R$, where $p + q = n - 1$.
:::

::: exercise exr:scon-plane {level=1}
Let $M$ be the plane $\mathbb{R}^2 \times \{0\}$ in $\mathbb{R}^3$ and $\varphi = (1 - \lvert x \rvert^2)^2$ for $\lvert x \rvert < 1$, $\varphi = 0$ elsewhere. Find $Q(\varphi)$. Compare it with the second derivative of the area of the graph of $t \varphi$.
:::

::: exercise exr:scon-diagonal-cost {level=1}
Find the cost of the diagonal from $(1,1)$ to $0$ and of the segment from $(1, 1)$ to $(1, 0)$ for each $k \ge 1$. Which one is cheaper?
:::

::: exercise exr:scon-catenoid-unstable {level=2}
The catenoid is the surface $(\cosh t \cos \alpha, \cosh t \sin \alpha, t)$ in $\mathbb{R}^3$. Show that $\lvert A \rvert^2 = 2 / \cosh^4 t$ and that the catenoid is minimal and not stable.
:::

::: exercise exr:scon-graphs-stable {level=2}
Let $M$ be a minimal hypersurface with a function $w > 0$ of class $C^2$ and $\Delta w + \lvert A \rvert^2 w = 0$. Show that $M$ is stable. Conclude that the graph of a solution of the minimal surface equation on an open set is stable. Hint: write $\varphi = w \eta$.
:::

::: exercise exr:scon-product-cone {level=2}
Let $p, q \ge 1$ and $a, b > 0$ with $a^2 + b^2 = 1$. For which $a$, $b$ is the cone over $S^p(a) \times S^q(b)$ in $\mathbb{R}^{p+1} \times \mathbb{R}^{q+1}$ minimal, away from its vertex? Here $S^p(a)$ is the sphere of radius $a$.
:::

::: exercise exr:scon-product-curvature {level=2}
Show that $\lvert A \rvert^2 = \frac{p + q}{r^2}$ on the minimal cone of @exr:scon-product-cone.
:::

::: exercise exr:scon-seven {level=2}
Which of the minimal cones over $S^p \times S^q$ with $p + q = 6$ are stable? Does the answer show which of them have least area?
:::

::: exercise exr:scon-hardy {level=2}
Let $n > 3$, and let $M \subset \mathbb{R}^n$ be a cone as in @prop:scon-cone-stability. Show that $\int_M \frac{\varphi^2}{r^2} \le \frac{4}{(n-3)^2} \int_M \lvert \nabla \varphi \rvert^2$ for $\varphi \in C_c^1(M)$. Show that no smaller constant is possible, and that equality holds only for $\varphi = 0$. Which power of $r$ belongs to the constant?
:::

::: exercise exr:scon-catenoid-identity {level=2}
Show that $\lvert \nabla A \rvert^2 = 2 \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2$ on a minimal surface in $\mathbb{R}^3$ where $A \ne 0$. Then test @thm:scon-simons-identity on the catenoid.
:::

::: exercise exr:scon-log-cutoff {level=2}
Prove the theorem of Bernstein for $m = 2$ without cones: use the stability of the graph, the bound for the area in @prop:mnsr-density, and the function $\varphi$ with $\varphi = 1$ for $r \le R$, $\varphi = 2 - \frac{\log r}{\log R}$ for $R \le r \le R^2$ and $\varphi = 0$ for $r \ge R^2$.
:::

::: exercise exr:scon-least-cost {level=2 compute=true}
Compute the least cost of a path from $(1, 1)$ to an axis for $k = 1, 2, 3$ on grids with $N = 20$, $40$ and $80$. How large is the distance to the value from the equation of the curve?
:::

::: exercise exr:scon-field-three {level=2}
Show that for $k = 3$ the right side of @eq:scon-divergence-field is $3 (u^2 - v^2)^3 (u^2 + v^2)$. How does $\operatorname{div} \xi$ behave near the cone?
:::

::: exercise exr:scon-exponents {level=3}
Let $n \ge 2$ be a real number. Show that there are $a > \frac{5-n}{2} > b$ with $a^2 < 2$ and $b^2 < 2$ if and only if $\lvert n - 5 \rvert < 2 \sqrt2$. Show that this is the same as $n - 2 > \frac{(n-3)^2}{4}$.
:::

::: exercise exr:scon-field-fails {level=3}
Let $k = 2$. At which points does $\operatorname{div} \xi$ in @lem:scon-subcalibration have the wrong sign? Can another field repair the proof?
:::

::: exercise exr:scon-lean {level=3 lean=true}
Prove in Lean that $n - 2 > \frac{(n-3)^2}{4}$ for real $n$ with $3 \le n \le 7$, and that this fails for $n = 8$.
:::

::: exercise exr:scon-ssy {level=4 source=schoensimonyau1975}
Let $M \subset \mathbb{R}^n$ be a stable minimal hypersurface, $n \ge 3$.

1. Show that $\lvert \nabla A \rvert^2 \ge \bigl( 1 + \frac{2}{n-1} \bigr) \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2$ where $A \ne 0$.
2. Show that $\int_M \lvert A \rvert^4 \zeta^4 \le C \int_M \lvert \nabla \zeta \rvert^4$ for all $\zeta \in C_c^1(M)$ with $\zeta \ge 0$, where $C$ depends on $n$ only.
3. Let $n = 3$ or $n = 4$, let $M$ be closed in $\mathbb{R}^n$ and $\mathcal{H}^{n-1}(M \cap B(0, R)) \le C R^{n-1}$ for all $R \ge 1$. Show that each component of $M$ is a hyperplane.
:::

## Talk about it

1. The cone has least area in $\mathbb{R}^8$ and not in $\mathbb{R}^6$. What becomes more expensive near the vertex when the dimension grows?
2. The proof of @thm:scon-simons needs one field, and the proof of @thm:scon-regularity needs a long chain of theorems. Why is it easier to show that a surface has least area than that all such surfaces are smooth?
3. A computer finds that no curve of a large class beats the diagonal. What would you need to turn this into a proof?

Project: make a table of the cones over $S^p \times S^q$ for $2 \le p + q \le 7$. Compute the cost of the straight ray and the least cost with the weight $u^p v^q$, and mark which cones pass the stability test.
