---
title: The Euler-Lagrange equation
---

The first variation formula and the fundamental lemma turn a question about all curves into a differential equation for one curve [@arnold1989, §12].

## The equation

::: theorem thm:varp-euler-lagrange (Euler-Lagrange equation)
Let $q \colon [a, b] \to \mathbb{R}^n$ be an admissible curve for which $t \mapsto L_v(q(t), q'(t), t)$ is $C^1$. This holds when $L$ and $q$ are $C^2$. Then $q$ is a stationary curve of $S$ if and only if
$$ \frac{d}{dt} \frac{\partial L}{\partial v^i}(q, q', t) = \frac{\partial L}{\partial q^i}(q, q', t) , \qquad i = 1, \dots, n , \quad a \le t \le b . $$ {#eq:varp-euler-lagrange}
This is the **Euler-Lagrange equation** of $L$.
:::

::: proof
Let $f = L_q - \frac{d}{dt}L_v$ along $q$, a continuous function. For $h$ with $h(a) = h(b) = 0$, @eq:varp-first-variation-parts gives $\delta S(q)[h] = \int_a^b f \cdot h \, dt$. If $f = 0$, then $q$ is stationary. If $q$ is stationary, then the integral vanishes for all smooth $h$ that vanish near $a$ and $b$, and $f = 0$ by @lem:varp-fundamental.
:::

::: lean thm:varp-euler-lagrange
:::

The equation is local: a piece of a stationary curve is stationary. It is Lagrange's equation of Chapter 2, now for an arbitrary integrand. For $L = \frac12 v^2 - \frac12 q^2$ it is $q'' = -q$, the equation of the oscillator.

::: example ex:varp-lines (Straight lines)
The length in $\mathbb{R}^n$ has $L = \lvert v \rvert$ on the set $v \ne 0$. Then $L_q = 0$ and $L_v = v/\lvert v \rvert$. A regular $C^2$ curve $\sigma$ is stationary exactly when $\sigma'/\lvert\sigma'\rvert$ is constant, that is when $\sigma$ is a segment, run through in one direction with any speed. For graphs $y(x)$ in the plane, @exr:varp-lines gets the same result.
:::

## A first integral

::: proposition prop:varp-beltrami (Beltrami's identity)
Let $L(q, v)$ be $C^2$ and not depend on $t$, and let $q$ be a $C^2$ admissible curve. If $q$ solves @eq:varp-euler-lagrange, then
$$ q' \cdot L_v(q, q') - L(q, q') = \text{const} . $$ {#eq:varp-beltrami}
Conversely, let $n = 1$, let @eq:varp-beltrami hold, and let each subinterval of $[a, b]$ contain a point with $q' \ne 0$. Then $q$ solves @eq:varp-euler-lagrange.
:::

::: lean prop:varp-beltrami
:::

The proof is @exr:varp-beltrami. It rests on the identity
$$ \frac{d}{dt}\big( q' \cdot L_v - L \big) = q' \cdot \Big( \frac{d}{dt} L_v - L_q \Big) . $$ {#eq:varp-beltrami-identity}
In mechanics the left side of @eq:varp-beltrami is the energy function (@def:lagm-energy-function). For $n = 1$ it reduces the Euler-Lagrange equation to an equation of the first order.

::: pitfall pit:varp-constants (Constant solutions of the first integral)
A constant curve has $q' = 0$, so it satisfies @eq:varp-beltrami for every $L$. It solves the Euler-Lagrange equation only if $L_q = 0$ there. After each use of @eq:varp-beltrami, check where $q' = 0$.
:::

## The brachistochrone

For a wire that is a graph $y(x)$ over $0 \le x \le a$, @eq:varp-descent-time is the integral of
$$ L(y, y') = \sqrt{\frac{1 + y'^2}{2gy}} , \qquad y > 0 . $$ {#eq:varp-brachistochrone-l}
At $x = 0$ the wire has $y = 0$, and there $L$ is not defined.

::: proposition prop:varp-brachistochrone (The brachistochrone) {lean="none: the proof needs a change of variables for curves that are not smooth at the start, which is not done in Lean"}
Let $a > 0$, $b > 0$ and $r > 0$.

1. The graph of the cycloid $x = r(\theta - \sin\theta)$, $y = r(1 - \cos\theta)$, $0 < \theta < 2\pi$, solves the Euler-Lagrange equation of @eq:varp-brachistochrone-l on $0 < x < 2\pi r$.
2. Exactly one $r > 0$ and one $\theta_1 \in (0, 2\pi)$ give a cycloid with $(x(\theta_1), y(\theta_1)) = (a, b)$. Its time of descent is $\theta_1\sqrt{r/g}$.
3. Consider all continuous $y \colon [0, a] \to \mathbb{R}$ with $y(0) = 0$ and $y(a) = b$ that are positive and $C^1$ on $(0, a]$. Among them the cycloid of part 2 has the least time of descent, and it is the only one with this time.
:::

Three of these curves are in @fig:varp-cycloid.

::: figure fig:varp-cycloid {fig=c8-varp-cycloid width=0.8}
A circle of radius $r = 1$ rolls below the line $y = 0$, and a point of its rim draws the cycloid. The scaled cycloids are the brachistochrones to the marked points. The one to $(5, 1)$ goes down to the depth $1.789660$ and comes up again.
:::

::: proof
*Part 1.* On $0 < \theta < 2\pi$ we have $dx/d\theta = r(1 - \cos\theta) > 0$. So $y$ is a smooth positive function of $x$, with $y' = \sin\theta/(1 - \cos\theta) = \cot(\theta/2)$. By @eq:varp-brachistochrone-l,
$$ y' L_v - L = \frac{1}{\sqrt{2gy}} \Big( \frac{y'^2}{\sqrt{1 + y'^2}} - \sqrt{1 + y'^2} \Big) = \frac{-1}{\sqrt{2g\,y(1 + y'^2)}} . $$ {#eq:varp-brachistochrone-integral}
On the cycloid $y(1 + y'^2) = 2r\sin^2(\theta/2)/\sin^2(\theta/2) = 2r$, so this is constant. Since $y' = 0$ only at $\theta = \pi$, the converse in @prop:varp-beltrami applies.

*Part 2.* The quotient $x/y = (\theta - \sin\theta)/(1 - \cos\theta)$ does not depend on $r$. Its derivative has the sign of
$$ (1 - \cos\theta)^2 - (\theta - \sin\theta)\sin\theta = 4\sin\tfrac\theta2 \, \Big( \sin\tfrac\theta2 - \tfrac\theta2\cos\tfrac\theta2 \Big) . $$
With $\varphi = \theta/2 \in (0, \pi)$, the function $\sin\varphi - \varphi\cos\varphi$ is $0$ at $0$ and has the derivative $\varphi\sin\varphi > 0$. So $x/y$ is strictly increasing. It tends to $0$ as $\theta \to 0$ and to $\infty$ as $\theta \to 2\pi$. It takes the value $a/b$ at exactly one $\theta_1$, and then $r = b/(1 - \cos\theta_1)$. The time is @eq:varp-cycloid-time.

*Part 3.* Put $z = \sqrt y$. Then $y' = 2zz'$, and $\sqrt{2g} \, T = \int_0^a F(z, z') \, dx$ with
$$ F(z, w) = \sqrt{z^{-2} + 4w^2} , \qquad z > 0 . $$ {#eq:varp-convex-integrand}
This $F$ is the length of the vector $(1/z, 2w)$. Since $1/z$ is strictly convex, the length increases with the first component $1/z > 0$, and the length is a convex function, $F$ is convex. It is strictly convex on segments along which $z$ is not constant. Let $z$ belong to the cycloid of part 2, and let $u \ne z$ belong to another curve with a finite time. By @prop:ext-convex-tangent, at each $x \in (0, a]$,
$$ F(u, u') - F(z, z') \ge F_z \cdot (u - z) + F_w \cdot (u' - z') , $$ {#eq:varp-tangent-inequality}
with the derivatives taken at $(z, z')$, and with a strict inequality where $u(x) \ne z(x)$, by strict convexity and the same inequality at the midpoint.

Let $0 < \delta < a$. A variation $z_s$ of $z$ on $[\delta, a]$ gives the variation $z_s^2$ of $y$. So $z$ is stationary for $F$ on $[\delta, a]$, since $y$ is stationary by part 1. Hence $F_z = \frac{d}{dx} F_w$, and the right side of @eq:varp-tangent-inequality is the derivative of $F_w \cdot (u - z)$. Since $u(a) = z(a)$, the integral of the left side over $[\delta, a]$ is at least $-F_w(\delta)\,(u(\delta) - z(\delta))$. Now $\lvert F_w \rvert = 4\lvert w \rvert/F \le 2$, and $u(\delta) - z(\delta) \to 0$ as $\delta \to 0$. So the integral over $[0, a]$ is at least $0$. It is positive, since @eq:varp-tangent-inequality is strict on some interval.
:::

So we do not only know that the cycloid is stationary on each interval away from the start. We know that it is the fastest graph. The proof does not cover curves that are not graphs over the $x$-axis. For the point $(\pi, 2)$ of @fig:varp-cycloid part 2 gives $\theta_1 = \pi$ and $r = 1$. For $(1, 1)$ it gives $\theta_1 = 2.412011$ and $r = 0.572917$, with the time $0.582895$ s against $0.638551$ s on the line. For $(5, 1)$ it gives $\theta_1 = 4.594586 > \pi$, $r = 0.894830$ and $1.387657$ s against $2.302328$ s.

## The catenary

::: example ex:varp-catenary (A soap film between two rings)
A soap film between two rings of radius $1$ with the centers $(\pm\ell, 0)$ on the $x$-axis is a surface of least area. A surface of revolution with the profile $y(x) > 0$ has the area $2\pi\int_{-\ell}^{\ell} y\sqrt{1 + y'^2} \, dx$. The Euler-Lagrange equation of $L = y\sqrt{1 + y'^2}$ is
$$ y\,y'' = 1 + y'^2 , $$ {#eq:varp-catenary}
by @exr:varp-catenary. Its solutions are the catenaries $y = c\cosh((x - x_0)/c)$ with $c > 0$. The equal ends give $x_0 = 0$ and $c\cosh(\ell/c) = 1$. With $u = \ell/c$ this is
$$ \ell = \frac{u}{\cosh u} , \qquad c = \frac{1}{\cosh u} . $$ {#eq:varp-catenary-ends}
The derivative of $u/\cosh u$ has the sign of $1 - u\tanh u$, and $u\tanh u$ increases from $0$ to $\infty$. So $\ell$ increases up to $u^* = 1.199679$ and then decreases to $0$. Its largest value is $\ell^* = 0.662743$. There are two catenaries for $\ell < \ell^*$, one for $\ell = \ell^*$ and none for $\ell > \ell^*$ (@fig:varp-catenary).

For $\ell = 0.5$ the radii of the necks are $c = 0.848338$ and $0.235095$, with the areas $5.991797$ and $6.845655$. Two disks that fill the rings have the area $2\pi = 6.283185$. Both catenaries are stationary, but the second one is not even better than the disks.
:::

::: figure fig:varp-catenary {fig=c8-varp-catenary width=0.8}
Left: the two catenaries through $(\pm 0.5, 1)$. Right: the half distance $\ell = u/\cosh u$ of the rings against $u = \ell/c$. A horizontal line meets the graph twice below $\ell^* = 0.662743$ and not at all above it.
:::

::: check chk:varp-euler-lagrange
1. Write the Euler-Lagrange equation of $L = \frac12 t\,v^2$ for $t > 0$ and solve it. Why does @prop:varp-beltrami not apply?
2. The curve $y = c$ satisfies @eq:varp-beltrami for the brachistochrone. Is it stationary?
3. Find the brachistochrone from $(0, 0)$ to $(\pi/2 - 1, 1)$ and its time.
:::
