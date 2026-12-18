---
title: The Hopf bifurcation
---

N4 stated the Hopf bifurcation theorem (@thm:lzn-hopf) and left the proof and the number $a$ to the literature. With the normal form @eq:bif-hopf-polar both can now be done. This section gives a formula for $a$ in terms of the Taylor coefficients, proves the theorem by a Poincaré map on a ray, and describes what happens when $a > 0$.

## The first Lyapunov coefficient

Let $x' = F(x, y)$, $y' = G(x, y)$ be a planar vector field with an equilibrium at $0$ whose eigenvalues are $\pm i\omega$, $\omega > 0$. A linear change of coordinates brings the linear part to the form $x' = -\omega y$, $y' = \omega x$, a rotation in the positive direction; @alg:bif-lyapunov-coefficient shows one way. Then
$$ x' = -\omega y + f(x, y) , \qquad y' = \omega x + g(x, y) , $$ {#eq:bif-hopf-coordinates}
where $f$ and $g$ and their first derivatives vanish at $0$.

::: definition def:bif-lyapunov-coefficient (First Lyapunov coefficient)
For the system @eq:bif-hopf-coordinates, with all derivatives taken at $0$, the **first Lyapunov coefficient** is
$$ a = \tfrac{1}{16} \big( f_{xxx} + f_{xyy} + g_{xxy} + g_{yyy} \big) + \tfrac{1}{16\omega} \big( f_{xy}(f_{xx} + f_{yy}) - g_{xy}(g_{xx} + g_{yy}) - f_{xx} g_{xx} + f_{yy} g_{yy} \big) . $$ {#eq:bif-lyapunov-coefficient}
:::

This is the number $a = \operatorname{Re} c_1$ of the normal form @eq:bif-hopf-normal at the critical parameter. Finding the change of variables that removes the quadratic terms, and then the cubic coefficient that remains, is long but direct; the result is @eq:bif-lyapunov-coefficient [@guckenheimer1983, Section 3.4]. When $f$ and $g$ have no quadratic terms the second bracket vanishes, and @exr:bif-hopf-average derives the first by averaging $r'$ over one turn.

The value of $a$ depends on the coordinates. A linear change that keeps the form @eq:bif-hopf-coordinates is a rotation followed by a scaling $x \mapsto kx$, and the scaling multiplies $a$ by $k^{-2}$. So only the sign of $a$ is a property of the system. The radius of the periodic orbit, which involves $a$, is measured in the same coordinates.

::: example ex:bif-van-der-pol (The van der Pol equation)
The equation $x'' - (\mu - x^2) x' + x = 0$ is the system $x' = y$, $y' = -x + (\mu - x^2) y$. At $0$ the Jacobian matrix $\left(\begin{smallmatrix} 0 & 1 \\ -1 & \mu \end{smallmatrix}\right)$ has the eigenvalues $\frac{\mu}{2} \pm i\sqrt{1 - \mu^2/4}$, so $\alpha(\mu) = \mu/2$ and $\omega(0) = 1$. At $\mu = 0$ the rotation goes the wrong way, and $v = -y$ brings the system to @eq:bif-hopf-coordinates: $x' = -v$, $v' = x - x^2 v$. So $f = 0$ and $g = -x^2 v$, with $g_{xxv} = -2$ and all other derivatives in @eq:bif-lyapunov-coefficient zero. Hence $a = -\frac18$. By @thm:bif-hopf below a stable periodic orbit is born as $\mu$ passes $0$, with the radius
$$ \sqrt{\frac{\alpha'(0) \mu}{|a|}} = \sqrt{\tfrac12 \cdot 8 \mu} = 2\sqrt\mu $$
to leading order. @fig:bif-hopf-super compares this with the orbits computed numerically.
:::

::: figure fig:bif-hopf-super {fig=n10-bif-hopf-super panels=3 width=1.0}
The van der Pol equation $x' = y$, $y' = -x + (\mu - x^2)y$. (a) For $\mu = -0.1$ the solution from $(1, 0)$ spirals into the stable focus. (b) For $\mu = 0.2$ the solutions from $(0.1, 0)$ and $(1.6, 0)$ approach the periodic orbit (accent). It crosses the positive $x$-axis at $0.8946$, close to the prediction $2\sqrt{0.2} = 0.8944$. (c) The amplitude, the largest $x$ on the periodic orbit, against $\mu$ (dots), and the curve $2\sqrt\mu$.
:::

::: example ex:bif-brusselator (The Brusselator)
Prigogine and Lefever's model of an oscillating chemical reaction [@prigogine1968] is
$$ x' = A - (B + 1)x + x^2 y , \qquad y' = Bx - x^2 y , $$
with constants $A, B > 0$. Its only equilibrium is $(A, B/A)$, with the Jacobian matrix
$$ J = \begin{pmatrix} B - 1 & A^2 \\ -B & -A^2 \end{pmatrix} , \qquad \operatorname{tr} J = B - 1 - A^2 , \quad \det J = A^2 . $$
With $B$ as the parameter, the eigenvalues are complex near $B_c = 1 + A^2$, with $\alpha(B) = \frac12 (B - B_c)$ and $\omega(B_c) = A$. In the coordinates $X = x - A$ and $Y = -A\big( (x - A) + (y - B/A) \big)$ the system at $B = B_c$ takes the form @eq:bif-hopf-coordinates with $\omega = A$, $g = 0$ and
$$ f = \Big( \frac1A - A \Big) X^2 - 2XY - X^3 - \frac1A X^2 Y . $$
Then $f_{xx} = 2/A - 2A$, $f_{xy} = -2$, $f_{yy} = 0$, $f_{xxx} = -6$, $f_{xyy} = 0$, and
$$ a = \frac{-6}{16} + \frac{-2(2/A - 2A)}{16A} = -\frac{A^2 + 2}{8A^2} . $$
So $a < 0$ for every $A$: as $B$ increases past $1 + A^2$, the equilibrium loses its stability and a stable oscillation appears (@exr:bif-brusselator).
:::

::: algorithm alg:bif-lyapunov-coefficient (The first Lyapunov coefficient)
1. input: a planar vector field $V$ and an equilibrium $p$ whose Jacobian matrix $J$ has trace $0$ and determinant $\omega^2 > 0$
2. let $v + iw$ be an eigenvector of $J$ for $i\omega$; with $P$ the matrix with the columns $w$ and $v$, the coordinates $u$ given by $x = p + Pu$ have the linear part $u' = (-\omega u_2, \omega u_1)$
3. write the field in the coordinates $u$ as $(-\omega u_2 + f, \; \omega u_1 + g)$
4. compute the derivatives of $f$ and $g$ of orders $2$ and $3$ at $0$, by central differences with step $h$
5. return $\omega$ and $a$ from @eq:bif-lyapunov-coefficient
:::

```go file=examples/N10/continuation/continuation.go region=lyapunov
f := func(x, y float64) float64 { r, _ := U(x, y); return r + omega*y }
g := func(x, y float64) float64 { _, r := U(x, y); return r - omega*x }
a = Taylor(f, g).Coefficient(omega)
```

Step 2 works because $J(v + iw) = i\omega(v + iw)$ gives $Jv = -\omega w$ and $Jw = \omega v$, so $J P = P \left(\begin{smallmatrix} 0 & -\omega \\ \omega & 0 \end{smallmatrix}\right)$. The eigenvector is fixed only up to a complex factor, and the program scales it so that $|v|^2 + |w|^2 = 2$. In its coordinates the Brusselator with $A = 1$ has $a = -\frac14$ instead of $-\frac38$, with the same sign. The test of the program also follows the field once around from $(r_0, 0)$ with $r_0 = 0.01$, and checks that the displacement is close to $2\pi a r_0^3/\omega$, as @eq:bif-hopf-displacement below predicts.

## The theorem

::: theorem thm:bif-hopf (Hopf bifurcation)
Let $V(x, \mu)$ be a $C^\infty$ family of vector fields on $\mathbb{R}^2$ with $V(0, \mu) = 0$. Suppose that $D_x V(0, \mu)$ has the eigenvalues $\alpha(\mu) \pm i\omega(\mu)$ with $\alpha(0) = 0$, $\omega(0) > 0$ and $\alpha'(0) \ne 0$, and that the first Lyapunov coefficient $a$ at $\mu = 0$ is not $0$. Then there are a neighbourhood $U$ of $0$ and a $\mu_0 > 0$ such that for $0 < |\mu| < \mu_0$:

1. if $\alpha'(0)\mu / a < 0$, the field $V_\mu$ has exactly one periodic orbit in $U$. Its radius, in the coordinates of @eq:bif-hopf-polar, is $\sqrt{-\alpha'(0)\mu/a} \, (1 + o(1))$, and its period is $2\pi/\omega(0) + o(1)$. It attracts the nearby solutions if $a < 0$ and repels them if $a > 0$;
2. if $\alpha'(0)\mu / a > 0$, the field $V_\mu$ has no periodic orbit in $U$.
:::

::: proof
A linear change of coordinates that depends smoothly on $\mu$ brings $D_x V(0, \mu)$ to the form $\left(\begin{smallmatrix} \alpha & -\omega \\ \omega & \alpha \end{smallmatrix}\right)$. By @thm:bif-normal-form, a further change $x = y + h_2(y) + h_3(y) + h_4(y)$, depending smoothly on $\mu$, gives the polar form @eq:bif-hopf-polar, and $a(0)$ is the first Lyapunov coefficient. Polar coordinates are singular at $0$, but $r' = \cos\theta \, x' + \sin\theta \, y'$ and $\theta' = (\cos\theta \, y' - \sin\theta \, x')/r$ are smooth functions of $(r, \theta, \mu)$, also for $r \le 0$, because $x'$ and $y'$ vanish at $0$. Near $r = 0$ we have $\theta' > \omega(0)/2 > 0$, so we may use $\theta$ as the time:
$$ \frac{dr}{d\theta} = R(r, \theta, \mu) = \frac{\alpha(\mu) r + a(\mu) r^3 + O(r^4)}{\omega(\mu) + O(r)} . $$
Let $r(\theta; r_0, \mu)$ be the solution with $r(0) = r_0$, and $P(r_0, \mu) = r(2\pi; r_0, \mu)$. This is the Poincaré map of the positive $x$-axis (@thm:orb-poincare-map). It is smooth, and $P(0, \mu) = 0$ since $R(0, \theta, \mu) = 0$. So the **displacement**
$$ D(r_0, \mu) = \frac{P(r_0, \mu) - r_0}{r_0} = \int_0^1 P_r(s r_0, \mu) \, ds - 1 $$
is smooth too, also at $r_0 = 0$.

A periodic orbit in a small disc about $0$ winds once around $0$, since $\theta$ increases, and it meets the positive axis in a fixed point of $P$. Conversely a fixed point $r_0 > 0$ of $P$ gives a periodic orbit. A point of the axis that returns after several turns is already a fixed point of $P$, because $P$ is increasing in $r_0$. Indeed, different solutions of the scalar equation for $r$ cannot cross. So the periodic orbits near $0$ correspond to the zeros of $D$ with $r_0 > 0$.

Three values of $D$ are needed. On $r = 0$ the linear equation $dr/d\theta = (\alpha/\omega) r$ gives $P_r(0, \mu) = e^{2\pi\alpha(\mu)/\omega(\mu)}$, so
$$ D(0, \mu) = e^{2\pi\alpha(\mu)/\omega(\mu)} - 1 , \qquad D_\mu(0, 0) = \frac{2\pi\alpha'(0)}{\omega(0)} \ne 0 . $$
For $\mu = 0$, $dr/d\theta = (a/\omega) r^3 + O(r^4)$, so $r(\theta) = r_0 + O(r_0^3)$ and
$$ P(r_0, 0) = r_0 + \frac{2\pi a}{\omega} r_0^3 + O(r_0^4) , \qquad D(r_0, 0) = \frac{2\pi a}{\omega} r_0^2 + O(r_0^3) , $$ {#eq:bif-hopf-displacement}
with $a = a(0)$ and $\omega = \omega(0)$. In particular $D(0, 0) = D_r(0, 0) = 0$ and $D_{rr}(0, 0) = 4\pi a/\omega$.

By @thm:bder-implicit-function, near $(0, 0)$ the zeros of $D$ form a smooth curve $\mu = m(r_0)$ with $m(0) = 0$. Differentiating $D(r_0, m(r_0)) = 0$ twice at $r_0 = 0$ gives $m'(0) = -D_r/D_\mu = 0$ and
$$ m''(0) = -\frac{D_{rr}(0, 0)}{D_\mu(0, 0)} = -\frac{2a}{\alpha'(0)} . $$
So $m(r_0) = k r_0^2 + O(r_0^3)$ with $k = -a/\alpha'(0) \ne 0$, and $m'(r_0) = 2k r_0 + O(r_0^2)$ has the sign of $k$ for small $r_0 > 0$. Hence $m$ is strictly monotone on $(0, \delta)$, with values of the sign of $k$. For small $\mu$ of the sign of $k$, that is with $\alpha'(0)\mu/a < 0$, there is exactly one $r^* \in (0, \delta)$ with $m(r^*) = \mu$, and $r^{*2} = (\mu/k)(1 + o(1))$, the stated radius. For $\mu$ of the other sign there is none. This proves the existence parts of 1 and 2.

For the stability, $P_r = 1 + D + r_0 D_r$, and $D(r^*, \mu) = 0$. Differentiating $D(r_0, m(r_0)) = 0$ once gives $D_r = -D_\mu \, m'$, and $D_\mu(r^*, \mu) = D_\mu(0, 0) + o(1)$. So
$$ P_r(r^*, \mu) = 1 - r^* D_\mu \, m'(r^*) = 1 + \frac{4\pi a}{\omega} r^{*2} (1 + o(1)) . $$
If $a < 0$ this lies in $(0, 1)$, and $r^*$ is an attracting fixed point of $P$ (@thm:orb-attracting): the solutions starting near the periodic orbit approach it. If $a > 0$ it exceeds $1$, and they move away. The period is $\int_0^{2\pi} d\theta/\theta'$ along the orbit, and $\theta' = \omega(\mu) + O(r^*)$.
:::

In the original coordinates the periodic orbit is the image of the circle of radius $r^*$ under a change of variables that is the identity up to terms of order $2$. So it is a closed curve within $O(r^{*2})$ of an ellipse.

## Supercritical and subcritical

The two signs of $a$ give different pictures. Take $\alpha'(0) > 0$, so that the equilibrium attracts for $\mu < 0$ and repels for $\mu > 0$.

- If $a < 0$ the bifurcation is **supercritical**. The stable periodic orbit exists for $\mu > 0$, on the side where the equilibrium has lost its stability, and its radius grows like $\sqrt\mu$. A system that passes $\mu = 0$ moves from rest to a small oscillation, and back when $\mu$ decreases again.
- If $a > 0$ the bifurcation is **subcritical**. A repelling periodic orbit exists for $\mu < 0$ and surrounds the stable equilibrium. It shrinks onto the equilibrium as $\mu \to 0$.

::: proposition prop:bif-subcritical (Subcritical Hopf bifurcation)
In the setting of @thm:bif-hopf suppose that $\alpha'(0) > 0$ and $a > 0$, and work in the coordinates of @eq:bif-hopf-polar. There is a $\delta > 0$ such that for small $\mu > 0$ every solution that starts in the disc $0 < r \le \delta$ leaves it. For small $\mu < 0$, the solutions that start inside the periodic orbit of @thm:bif-hopf tend to $0$, and those that start between the orbit and the circle $r = \delta$ leave the disc.
:::

::: proof
Choose $\delta$ such that $a(\mu) r^3 + O(r^4) \ge \frac{a}{2} r^3$ in @eq:bif-hopf-polar for $0 < r \le \delta$ and all small $\mu$, where $a = a(0) > 0$. For $\mu > 0$ we have $\alpha(\mu) > 0$, so $r' \ge \alpha r + \frac{a}{2} r^3 \ge \frac a2 r^3 > 0$ for $0 < r \le \delta$. Then $r$ increases, and if it stayed at most $\delta$ forever, $r' \ge \frac a2 r(0)^3$ would make it grow beyond every bound. For $\mu < 0$ the map $P$ of the proof has exactly one fixed point $r^*$ in $(0, \delta)$, and $P(r_0) < r_0$ for $r_0 < r^*$ since $D(r_0, \mu) \to e^{2\pi\alpha/\omega} - 1 < 0$ as $r_0 \to 0$. So the points of the axis inside the orbit move monotonically to a fixed point below $r^*$, which can only be $0$. Outside, $P(r_0) > r_0$, and the same argument shows that the orbit cannot stay in the disc.
:::

So in a subcritical bifurcation the equilibrium, stable for $\mu < 0$, has a basin of attraction whose size shrinks to $0$ as $\mu \to 0$. When $\mu$ passes $0$ the solutions jump to whatever attracts them far away. The model
$$ r' = \mu r + r^3 - r^5 , \qquad \theta' = 1 $$ {#eq:bif-subcritical-model}
has $a = 1$, and the term $-r^5$ supplies a far attractor. Its periodic orbits are the circles with $\mu + r^2 - r^4 = 0$, that is $r^2 = \frac12 \big( 1 \pm \sqrt{1 + 4\mu} \big)$. For $-\frac14 < \mu < 0$ there are two: the small repelling one of @thm:bif-hopf and a large attracting one. They meet at $\mu = -\frac14$, $r = 1/\sqrt2$, in a fold of periodic orbits, and for $\mu < -\frac14$ neither exists. Starting at rest with $\mu < 0$ and increasing $\mu$ past $0$, the system jumps to the large orbit of radius about $1$. Decreasing $\mu$ again, it stays on the large orbit until $\mu = -\frac14$, and only then falls back to rest. This is **hysteresis**: on $(-\frac14, 0)$ the state depends on the history (@fig:bif-hopf-sub).

::: figure fig:bif-hopf-sub {fig=n10-bif-hopf-sub panels=2 width=1.0}
The model @eq:bif-subcritical-model. (a) For $\mu = -0.15$ the stable equilibrium, the repelling periodic orbit of radius $0.4287$ (dashed) and the attracting one of radius $0.9035$ (accent). Two solutions start near the dashed circle and leave it on either side. (b) The radii of the periodic orbits against $\mu$: the attracting branch (accent), the repelling branch (dashed) that leaves $r = 0$ at $\mu = 0$, the fold at $\mu = -\frac14$, and the hysteresis loop (arrows).
:::

::: check chk:bif-hopf
1. Compute the first Lyapunov coefficient of $x' = -y - x^3$, $y' = x - y^3$.
2. For @eq:lzn-hopf-example, $\alpha(\mu) = \mu$ and $a = -1$. What does @thm:bif-hopf give for the radius, and how does it compare with the exact radius?
3. In @eq:bif-subcritical-model with $\mu = -0.1$, what are the radii of the two periodic orbits, and which one does a solution starting at $r = 0.5$ approach?
:::
