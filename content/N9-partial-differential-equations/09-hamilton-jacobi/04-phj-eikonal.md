---
title: The eikonal equation
---

We solve $|\nabla u| = 1$ in the plane with $u = 0$ on a smooth curve. The aim is to see the first point where the smooth solution ends.

Let $\gamma \colon I \to \mathbb{R}^2$ be a curve of class $C^2$ with $|\gamma'| = 1$ on an open interval $I$, let $J(x_1, x_2) = (-x_2, x_1)$, and let $\nu(y) = J\gamma'(y)$ be the unit normal on its left side. The signed curvature $\kappa$ of @eq:cur-signed-curvature is defined by $\gamma'' = \kappa \nu$. It is positive where the curve bends toward $\nu$. Since $J^2 = -1$, we have $\nu' = J\gamma'' = \kappa J\nu = -\kappa\gamma'$.

We take $F = \frac12 (|p|^2 - 1)$. The characteristic system @eq:phj-system is
$$ x' = p , \qquad z' = |p|^2 = 1 , \qquad p' = 0 . $$
The slope on the curve is normal to the curve by @eq:phj-admissible, and it has the length $1$. We choose $\nu$. The solution is
$$ X(y, s) = \gamma(y) + s\nu(y) , \qquad Z = s , \qquad P = \nu(y) . $$ {#eq:phj-normals}
So the characteristics are the straight normals of the curve, and the value $s$ is the length along the normal.

::: proposition prop:phj-eikonal (Distance to a curve and the first focal point)
Let $\gamma$, $\nu$ and $\kappa$ be as above.

1. Each $y_0 \in I$ has an interval $V_0 \ni y_0$ and an open set $N \supseteq \gamma(V_0)$ with exactly one $C^2$ solution $u$ of $|\nabla u| = 1$ on $N$ with $u = 0$ on $\gamma(V_0)$ and $\nabla u(\gamma(y_0)) = \nu(y_0)$. It is given by $u(\gamma(y) + s\nu(y)) = s$.
2. Let $D \subseteq N$ be an open disc around $\gamma(y_0)$. If $x$ is close enough to $\gamma(y_0)$, then $|u(x)|$ is the distance from $x$ to the arc $\gamma(V_0) \cap D$.
3. The derivative of $X$ is invertible at $(y, s)$ if and only if $s\kappa(y) \ne 1$. For $\kappa(y) > 0$ it first fails along the normal at $s = \frac{1}{\kappa(y)}$, the center of the osculating circle.
4. If $y \in I$ and $\gamma(y)$ is a point of the curve nearest to $x$, then $x = \gamma(y) + s\nu(y)$ with $|s| = |x - \gamma(y)|$ and $s\kappa(y) \le 1$.
:::

::: proof
Part 1 is @thm:phj-local with $n = 2$, $g = 0$ and $p_0 = \nu(y_0)$. The matrix @eq:phj-noncharacteristic has the orthonormal columns $\gamma'(y_0)$ and $\nu(y_0)$. The proof of the theorem gives the formula.

Part 2. For $x \in D$ and each point $\gamma(\eta) \in D$ with $\eta \in V_0$ the mean value inequality along the segment gives $|u(x)| = |u(x) - u(\gamma(\eta))| \le |x - \gamma(\eta)|$. If $x$ is close enough to $\gamma(y_0)$, then $x = \gamma(y) + s\nu(y)$ with $y$ so close to $y_0$ that $\gamma(y) \in D$. For this point $|x - \gamma(y)| = |s| = |u(x)|$. So $|u(x)|$ is the minimum.

Part 3. By @eq:phj-normals, $X_y = \gamma' + s\nu' = (1 - s\kappa)\gamma'$ and $X_s = \nu$, so $\det(X_y, X_s) = 1 - s\kappa(y)$. The center of the osculating circle is $\gamma + \frac1\kappa \nu$ (@def:osculating-circle).

Part 4. The function $f(\eta) = \frac12 |x - \gamma(\eta)|^2$ has a minimum at $\eta = y$. So $f'(y) = -(x - \gamma) \cdot \gamma' = 0$, which gives $x - \gamma(y) = s\nu(y)$. Also $0 \le f''(y) = |\gamma'|^2 - (x - \gamma) \cdot \gamma'' = 1 - s\kappa(y)$.
:::

The point $\gamma(y) + \frac{1}{\kappa(y)}\nu(y)$ is the [focal point]{.idx} of the normal at $y$. Neighboring normals meet there to the first order, and light that leaves the curve along its normals becomes bright there. The focal points form the [focal curve]{.idx}, which is the curve of the centers of curvature. By part 4 the normal gives the distance to the curve at most up to its focal point. It may stop earlier, when another part of the curve is nearer.

::: example ex:phj-parabola (The distance to a parabola)
Let the curve be $\gamma(a) = (a, a^2)$ with the normal $\nu = \frac{(-2a, 1)}{\sqrt{1 + 4a^2}}$ that points up. Its curvature is $\kappa = 2(1 + 4a^2)^{-3/2}$. So the focal point is
$$ \gamma + \frac1\kappa \nu = (a, a^2) + \frac{1 + 4a^2}{2} (-2a, 1) = \big( {-4a^3} , \; 3a^2 + \tfrac12 \big) . $$
The focal curve is $16(x_2 - \frac12)^3 = 27x_1^2$, with a cusp at $(0, \frac12)$. The shortest focal distance is $\frac12$, at the vertex, where the curvature $2$ is largest.

The distance from the point $(0, h)$ on the axis is the minimum of $a^2 + (a^2 - h)^2$ over $a$, a quadratic function of $a^2 \ge 0$. For $h > 0$ it gives
$$ d(0, h) = \begin{cases} h , & 0 < h \le \frac12 , \\ \sqrt{h - \frac14} , & h \ge \frac12 . \end{cases} $$
For $h > \frac12$ there are two nearest points, with $a = \pm\sqrt{h - 1/2}$. By @prop:phj-distance the distance has no derivative there. So the smooth solution ends at the cusp, and a line of corners starts from it, as in @fig:phj-parabola.
:::

::: figure fig:phj-parabola {fig=n9-phj-parabola width=0.75}
The normals of the parabola $x_2 = x_1^2$ on its inner side, each drawn to its focal point $(-4a^3, 3a^2 + \frac12)$, for $a = -1, -\frac{9}{10}, \dots, 1$. The focal curve has a cusp at $(0, \frac12)$, at the distance $\frac12$ from the vertex. On the dashed line above the cusp the distance to the parabola has a corner.
:::

In the opening of the chapter the largest curvature of the ellipse with half axes $2$ and $1$ is $2$, at the ends of the long axis. So there the corners start at the time $\frac12$, at the distance $\frac12$ from the ends (@exr:phj-ellipse).

## Two speeds

Let light have the speed $c_1$ below the line $x_2 = 0$ and the speed $c_2$ above it. The equation is $|\nabla u| = \frac{1}{c_1}$ below and $|\nabla u| = \frac{1}{c_2}$ above. A plane front arrives from below in the direction $(\sin \theta_1, \cos \theta_1)$, so that $u = \frac{1}{c_1}(x_1 \sin \theta_1 + x_2 \cos \theta_1)$ for $x_2 \le 0$. We look for a continuous $u$ that is of class $C^1$ on each closed side.

The two sides have the same values on the line, so they have the same derivative along it. Above the line this gives $u_{x_1} = \frac{\sin \theta_1}{c_1}$ at $x_2 = 0$. If the gradient above is $\frac{1}{c_2}(\sin \theta_2, \cos \theta_2)$, then
$$ \frac{\sin \theta_1}{c_1} = \frac{\sin \theta_2}{c_2} . $$ {#eq:phj-snell}
This is Snell's law of refraction. The characteristics above the line are straight lines in the direction $(\sin \theta_2, \cos \theta_2)$, and $u = \frac{1}{c_2}(x_1 \sin \theta_2 + x_2 \cos \theta_2)$ is the solution there. The front breaks at the line, and it stays continuous, as @fig:phj-snell shows.

::: figure fig:phj-snell {fig=n9-phj-snell width=0.75}
A plane front crosses the line between two media with the speeds $c_1 = 1$ below and $c_2 = \frac23$ above. Here $\sin \theta_1 = \frac35$ and $\sin \theta_2 = \frac25$, so $\theta_1 = 36.9^\circ$ and $\theta_2 = 23.6^\circ$. The thin lines are fronts at equal steps of time, and the arrows are characteristics.
:::

If $c_2 > c_1$ and $\sin \theta_1 > \frac{c_1}{c_2}$, then @eq:phj-snell would need $\sin \theta_2 > 1$. The slope along the line is already larger than $\frac{1}{c_2}$, so no real solution above the line has these values. In optics this is total reflection.

When the speed varies smoothly, the characteristics are no longer straight. For $F = \frac12 (|p|^2 - c(x)^{-2})$ the system gives $x' = p$ and $p' = \frac12 \nabla (c^{-2})$, so $x'' = \frac12 \nabla(c^{-2})$. The rays bend toward the region where the speed is smaller.

::: check chk:phj-eikonal
1. The curve is the unit circle, run through counterclockwise. Where are the focal points of its normals?
2. Compute the focal point of the normal of $x_2 = x_1^2$ at $(\frac12, \frac14)$, and compare it with @ex:cur-osculating-parabola.
3. A front goes from the speed $1$ to the speed $2$. For which angles $\theta_1$ does a front exist on the second side?
:::
