---
title: Trapping regions
---

To use @thm:pbt-poincare-bendixson we need a solution that stays in a compact set and a reason why its limit set holds no equilibrium. Both come from a region that the flow enters and cannot leave.

::: definition def:pbt-trapping (Trapping region)
A **trapping region** for @eq:pbt-system is a compact set $K \subseteq W$ that is positively invariant: $\varphi_t(\boldsymbol{\xi})$ exists and lies in $K$ for all $\boldsymbol{\xi} \in K$ and $t \ge 0$.
:::

::: lean def:pbt-trapping
:::

It is enough to check the boundary.

::: lemma lem:pbt-boundary (Checking the boundary)
Let $K \subseteq W$ be compact, and suppose that each point $\mathbf{q}$ of the boundary of $K$ has a $\delta > 0$ with $\varphi_t(\mathbf{q}) \in K$ for $0 \le t < \delta$. Then $K$ is a trapping region.
:::

::: proof
Let $\boldsymbol{\xi} \in K$, and let $t^*$ be the supremum of the times $s$ in the interval of existence such that $\varphi_t(\boldsymbol{\xi}) \in K$ for $0 \le t \le s$. While the solution stays in the compact set $K$ it cannot end, by @thm:exu-blowup, so if $t^* < \infty$ the solution exists at $t^*$, and $\mathbf{q} = \varphi_{t^*}(\boldsymbol{\xi}) \in K$ since $K$ is closed. If $\mathbf{q}$ is an interior point of $K$, the solution stays in $K$ a little longer by continuity. If $\mathbf{q}$ is on the boundary, it stays in $K$ for $t^* \le t < t^* + \delta$ by the hypothesis. Both contradict the choice of $t^*$, so $t^* = \infty$.
:::

The hypothesis holds at a point $\mathbf{q}$ of a smooth piece of the boundary where $\mathbf{f}(\mathbf{q})$ points strictly into $K$, and at points where the boundary is itself a piece of an orbit. At corners and at points where $\mathbf{f}$ is tangent to the boundary it needs a separate look.

## An annulus

::: example ex:pbt-annulus (A cycle in an annulus)
Consider
$$ x' = x - y - x^3 , \qquad y' = x + y - y^3 . $$ {#eq:pbt-annulus}
By @eq:pbt-polar-rules,
$$ r r' = x^2 - x^4 + y^2 - y^4 = r^2 - r^4 c(\theta) , \qquad c(\theta) = \cos^4 \theta + \sin^4 \theta , $$
and $c(\theta) = 1 - \frac12 \sin^2 2\theta$ lies in $[\frac12, 1]$. Also $r^2 \theta' = x y' - y x' = r^2 + x y (x^2 - y^2)$, so
$$ \theta' = 1 + \tfrac14 r^2 \sin 4\theta \ge 1 - \tfrac14 r^2 . $$
On the circle $r = \frac12$ we get $r' = \frac12 (1 - \frac14 c) > 0$, and on the circle $r = \frac32$ we get $r' = \frac32 (1 - \frac94 c) < 0$, since $\frac94 c \ge \frac98$. So the field points strictly into the closed annulus $K = \{ \frac12 \le r \le \frac32 \}$ on both circles, and $K$ is a trapping region by @lem:pbt-boundary. In $K$ we have $\theta' \ge 1 - \frac{9}{16} > 0$, so $K$ contains no equilibrium. For any $\boldsymbol{\xi} \in K$ the limit set $\omega(\boldsymbol{\xi})$ lies in $K$, and @thm:pbt-poincare-bendixson shows that it is a periodic orbit.

There is only one. At the point where the radius of a periodic orbit is smallest, $r' = 0$, so $r^2 c(\theta) = 1$ and $r \ge 1$. At the point where it is largest, also $r^2 c(\theta) = 1$, and $r \le \sqrt 2$. So every periodic orbit in $K$ lies in the ring $D = \{ 0.9 < r < 1.5 \}$, where the divergence $2 - 3r^2$ is negative. By @exr:phpl-dulac-annulus with the Dulac function $B = 1$, the ring $D$ contains at most one closed orbit. The computed cycle has the period $6.8513$ and reaches $|x| = 1.1470$.
:::

## Equilibria that repel

A trapping region can contain equilibria, as long as no limit set can contain them.

::: theorem thm:pbt-trapping (A cycle in a trapping region)
Let $K$ be a trapping region that contains a point which is not an equilibrium, and let every equilibrium in $K$ be repelling: both eigenvalues of its Jacobian matrix have positive real part. Then $K$ contains a periodic orbit.
:::

::: proof
Let $\boldsymbol{\xi} \in K$ be a point that is not an equilibrium. Its solution stays in $K$ for $t \ge 0$. Suppose that $\omega(\boldsymbol{\xi})$ contains an equilibrium $\mathbf{p}$, and let $\delta$, $C$ and $\mu$ be as in @prop:lzn-repelling. There are times $t_k \to \infty$ with $|\varphi_{t_k}(\boldsymbol{\xi}) - \mathbf{p}| < \delta$, and then
$$ |\boldsymbol{\xi} - \mathbf{p}| = |\varphi_{-t_k}(\varphi_{t_k}(\boldsymbol{\xi})) - \mathbf{p}| \le C e^{-\mu t_k} \delta \to 0 . $$
So $\boldsymbol{\xi} = \mathbf{p}$, a contradiction. Hence $\omega(\boldsymbol{\xi})$ contains no equilibrium, and it is a periodic orbit in $K$ by @thm:pbt-poincare-bendixson.
:::

In the plane, both eigenvalues of a $2 \times 2$ matrix have positive real part exactly when its trace and its determinant are positive (@sec:lsys-planar). The theorem says nothing about how many periodic orbits there are; by @thm:phpl-orbit-encloses each of them surrounds an equilibrium.

::: example ex:pbt-glycolysis (Oscillations in glycolysis)
Sel'kov's model of a step of glycolysis, the breakdown of sugar in a cell, is
$$ x' = -x + a y + x^2 y , \qquad y' = b - a y - x^2 y , $$ {#eq:pbt-glycolysis}
where $x$ and $y$ are the concentrations of two chemicals, ADP and F6P, and $a, b > 0$. The two nullclines are $y = x / (a + x^2)$, where $x' = 0$, and $y = b / (a + x^2)$, where $y' = 0$. Adding the equations gives $(x + y)' = b - x$, so the only equilibrium is $\mathbf{p} = (b, b / (a + b^2))$. Its Jacobian matrix is
$$ \begin{pmatrix} -1 + 2xy & a + x^2 \\ -2xy & -(a + x^2) \end{pmatrix} , $$
with the determinant $a + b^2 > 0$ at $\mathbf{p}$ and the trace
$$ \tau = -\frac{b^4 + (2a - 1) b^2 + a + a^2}{a + b^2} . $$
For $a = 0.08$ and $b = 0.6$ the numerator is $0.1296 - 0.3024 + 0.0864 = -0.0864$, so $\tau > 0$ and $\mathbf{p}$ repels.

A trapping region is the pentagon $K$ of @fig:pbt-glycolysis, bounded by five segments.

- On the side $x = 0$, $0 \le y \le b/a$, we have $x' = a y \ge 0$.
- On the side $y = 0$ we have $y' = b > 0$.
- On the side $y = b/a$, $0 \le x \le b$, we have $y' = -x^2 b / a \le 0$.
- From the corner $(b, b/a)$ a side of slope $-1$ runs down to the nullcline $y = x/(a + x^2)$. On it $x \ge b$, so $(x + y)' = b - x \le 0$.
- From there a vertical side runs down to the $x$ axis. On it $y \le x / (a + x^2)$, so $x' \le 0$.

So the field points into $K$ or along its boundary at each point. The points where it is tangent need the separate look of @lem:pbt-boundary, and @exr:pbt-glycolysis-corners does it. By @thm:pbt-trapping, $K$ contains a periodic orbit. The computed cycle has the period $9.6226$, with $x$ between $0.245$ and $1.518$. The concentrations oscillate, as they do in yeast cells.
:::

::: figure fig:pbt-glycolysis {fig=n4-pbt-glycolysis width=0.7}
The glycolysis model @eq:pbt-glycolysis with $a = 0.08$ and $b = 0.6$. The pentagon $K$ (gray) is a trapping region, the nullclines are dashed, and the equilibrium $\mathbf{p}$ repels. Solutions from inside and outside tend to the cycle (accent).
:::

## The van der Pol cycle

For the van der Pol system no circle or polygon works as a trapping region, since the flow turns around the origin and the friction changes sign. The equation is the case $g(x) = \mu (x^2 - 1)$, $h(x) = x$ of the **Liénard equation** $x'' + g(x) x' + h(x) = 0$, and Liénard's change of variables gives a better plane. Let
$$ F(x) = \mu \Big( \frac{x^3}{3} - x \Big) , \qquad y = x' + F(x) . $$
Then $y' = x'' + \mu (x^2 - 1) x' = -x$ for each solution of $x'' - \mu (1 - x^2) x' + x = 0$, so
$$ x' = y - F(x) , \qquad y' = -x . $$ {#eq:pbt-lienard-plane}
The map $(x, x') \mapsto (x, x' + F(x))$ is a diffeomorphism of the plane that takes the orbits of @eq:pbt-van-der-pol to those of @eq:pbt-lienard-plane, so periodic orbits correspond. The system is symmetric: since $F$ is odd, $(x(t), y(t))$ is a solution exactly when $(-x(t), -y(t))$ is one.

::: proposition prop:pbt-van-der-pol (The van der Pol equation has a cycle)
For every $\mu > 0$ the van der Pol system @eq:pbt-van-der-pol has a periodic orbit.
:::

::: proof
We work in the plane of @eq:pbt-lienard-plane, with $E = \frac12 (x^2 + y^2)$, so that
$$ \frac{dE}{dt} = x (y - F(x)) - y x = -x F(x) , \qquad dE = F(x) \, dy . $$ {#eq:pbt-lienard-energy}
The second form holds along solutions in $x > 0$, where $y' = -x < 0$ and $y$ can serve as the parameter.

*The half orbit.* Let $\alpha > 0$. The solution from $(0, \alpha)$ moves right, with $x' = \alpha > 0$. While it stays above the curve $y = F(x)$ it moves right and down. Since $y \le \alpha$ there, $x$ stays below the root of $F(x) = \alpha$, and $y' = -x$ is bounded away from $0$, so the solution reaches the curve. It crosses it vertically and then moves left and down below it, until it reaches the $y$ axis at a point $(0, -\beta)$ with $\beta > 0$. Call this half orbit $\Gamma_\alpha^+$. On it $x$ increases to its largest value and then decreases, and $y$ decreases.

*The energy balance.* Along $\Gamma_\alpha^+$,
$$ \tfrac12 (\beta^2 - \alpha^2) = \Delta E . $$
Let $b = 2\sqrt3$, with $F(b) = 6 \sqrt3 \mu$ and $b^2/2 = 6$, and let $\alpha \ge 7 + 6\sqrt3 \mu$. On $[0, b]$ we have $F \le F(b)$. While $y \ge \alpha - 6$ on the upper part of $\Gamma_\alpha^+$ with $0 \le x \le b$, we have $y - F(x) \ge 1$ and $|dy/dx| = x / (y - F(x)) \le x$, so $y \ge \alpha - x^2/2 \ge \alpha - 6$. So the half orbit reaches $x = b$ at a point $(b, y_1)$ with $y_1 \ge \alpha - 6$, and it comes back to $x = b$ at a point $(b, y_2)$ with $y_2 < F(b)$. Split $\Gamma_\alpha^+$ at these two points into three pieces.

1. On the first piece, $dt = dx / (y - F)$ with $y - F \ge 1$, and $-x F(x) = \mu x^2 (1 - x^2/3)$ is positive only for $0 < x < \sqrt 3$. So
$$ \Delta E_1 \le \int_0^{\sqrt3} \mu x^2 \Big( 1 - \frac{x^2}{3} \Big) dx = \frac{2\sqrt3}{5} \mu . $$
2. On the second piece $x \ge b$, so $F(x) \ge F(b)$, and $y$ falls from $y_1$ to $y_2$. By @eq:pbt-lienard-energy,
$$ \Delta E_2 = -\int_{y_2}^{y_1} F \, dy \le -6\sqrt3 \mu \, (y_1 - y_2) \le -6\sqrt3 \mu \, (\alpha - 6 - 6\sqrt3 \mu) . $$
3. On the third piece $0 \le x \le b$, and $-F(x) \le -F(1) = \frac23 \mu$, while $y$ falls from $y_2 < 6\sqrt3\mu$ to $-\beta$. So
$$ \Delta E_3 = \int_{-\beta}^{y_2} (-F) \, dy \le \tfrac23 \mu \, (6\sqrt3 \mu + \beta) . $$

Adding, and writing $\frac23 \mu \beta = \frac23 \mu (\beta - \alpha) + \frac23 \mu \alpha$,
$$ (\beta - \alpha) \Big( \frac{\beta + \alpha}{2} - \frac{2\mu}{3} \Big) \le c - \Big( 6\sqrt3 - \frac23 \Big) \mu \alpha , $$ {#eq:pbt-lienard-balance}
where $c = \frac{2\sqrt3}{5} \mu + 36\sqrt3 \mu + (108 + 4\sqrt3) \mu^2$ does not depend on $\alpha$. Choose $\alpha$ so large that the right side is negative and $\alpha > \frac23 \mu$. If $\beta \ge \alpha$, the left side would be at least $0$. So $\beta < \alpha$.

*The trapping region.* By the symmetry, the solution from $(0, -\alpha)$ runs along the mirror image $\Gamma_\alpha^- = -\Gamma_\alpha^+$ to $(0, \beta)$. Since $y$ is monotone on each half orbit, $\Gamma_\alpha^+$ is the graph $x = X(y) > 0$, $-\beta < y < \alpha$, and $\Gamma_\alpha^-$ is the graph $x = -X(-y)$, $-\alpha < y < \beta$. Let $X_+ = X$ on $(-\beta, \alpha)$ and $X_+ = 0$ elsewhere, and $X_-(y) = X_+(-y)$. Then
$$ K = \{ (x, y) : -\alpha \le y \le \alpha , \ -X_-(y) \le x \le X_+(y) \} $$
is compact. Its boundary consists of the two half orbits and the two segments $\{0\} \times [\beta, \alpha]$ and $\{0\} \times [-\alpha, -\beta]$, as @fig:pbt-trapping shows. A solution on a half orbit stays on it until it reaches the $y$ axis. On the upper segment the field is $(y, 0)$ with $y > 0$, and on the lower one it is $(y, 0)$ with $y < 0$, and in both cases it points into $K$. By @lem:pbt-boundary, $K$ is a trapping region.

*The equilibrium.* The only equilibrium of @eq:pbt-lienard-plane is $\mathbf{0}$, with the Jacobian matrix $\begin{pmatrix} \mu & 1 \\ -1 & 0 \end{pmatrix}$, whose trace $\mu$ and determinant $1$ are positive. So it repels, and @thm:pbt-trapping gives a periodic orbit in $K$.
:::

::: figure fig:pbt-trapping {fig=n4-pbt-trapping width=0.7}
The trapping region $K$ (gray) of the proof of @prop:pbt-van-der-pol for $\mu = 1$ in the Liénard plane, with $\alpha = 4$. The half orbit from $(0, 4)$ crosses the cubic $y = F(x)$ (dashed) and reaches the $y$ axis at $(0, -\beta)$ with $\beta < 4$; its mirror image closes the region. The cycle (accent) lies inside. The crude bounds of the proof need $\alpha > 18.3$ here.
:::

The map $\alpha \mapsto \beta$ gives a second view of the proof. For small $\alpha$ the half orbit stays in the strip $|x| < \sqrt 3$, where $dE/dt = -x F(x) > 0$, so $\beta > \alpha$. For large $\alpha$ the proof gives $\beta < \alpha$. The map is continuous, so it has a fixed point $\alpha^*$, and the half orbit from $(0, \alpha^*)$ together with its mirror image is a closed orbit. The proof gives existence only. Uniqueness needs a finer study of this map, and @sec:pbt-poincare-map states the result.

::: check chk:pbt-trapping
1. Is the closed disc $r \le 2$ a trapping region for @eq:pbt-polar? Does it satisfy the hypotheses of @thm:pbt-trapping?
2. For the annulus of @ex:pbt-annulus, why does @thm:pbt-poincare-bendixson apply directly, without @thm:pbt-trapping?
3. In the Liénard plane with $\mu = 1$, compute $dE/dt$ at the point $(2, 0)$. Does the energy grow?
:::
