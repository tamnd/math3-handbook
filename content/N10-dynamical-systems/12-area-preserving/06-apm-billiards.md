---
title: Billiards
---

A ball rolls without friction inside a table and bounces off the edge, with the angle of reflection equal to the angle of incidence. Take a round table of radius $1$, and let the ball leave the point at arc length $s$ at the angle $\alpha \in (0, \pi)$ to the tangent. The chord it follows cuts off an arc of length $2\alpha$, and it meets the circle again at the same angle. So the bounces follow the map $(s, \alpha) \mapsto (s + 2\alpha, \alpha)$, a twist map of the annulus with a circle of fixed angle through every point.

::: definition def:apm-billiard (Billiard map)
Let $\Gamma$ be a closed curve of class $C^2$ and length $\ell$ that bounds a convex set, with curvature positive everywhere, and let $\gamma(s)$ be its point at arc length $s$, counterclockwise. The **billiard map** $B$ takes $(s, \alpha)$, with $\alpha \in (0, \pi)$, to $(s', \alpha')$. Here $\gamma(s')$ is the next point of $\Gamma$ on the ray from $\gamma(s)$ at the angle $\alpha$ to $\gamma'(s)$, and $\alpha'$ is the angle from $\gamma'(s')$ to the reflected direction. We use $p = -\cos\alpha \in (-1, 1)$ in place of $\alpha$.
:::

::: proposition prop:apm-billiard-area (The billiard map keeps area)
In the coordinates $(s, p)$ the billiard map is a twist map of the cylinder of circumference $\ell$. The function $h(s, s') = -|\gamma(s') - \gamma(s)|$ generates it in the sense of @thm:apm-generating-function.
:::

::: proof
Let $L(s, s') = |\gamma(s') - \gamma(s)|$ for $s < s' < s + \ell$, and $u = (\gamma(s') - \gamma(s))/L$. Then $\partial L/\partial s = -\langle u, \gamma'(s) \rangle = -\cos\alpha = p$. Also $\partial L/\partial s' = \langle u, \gamma'(s') \rangle = \cos\alpha' = -p'$, since the reflection keeps the tangential component of $u$. Thus $p = -\partial_1 h$ and $p' = \partial_2 h$, which is @eq:apm-generating. Differentiating once more gives $\partial_1 \partial_2 L = \sin\alpha \sin\alpha' / L > 0$, so $\partial_1 \partial_2 h < 0$. Part 1 of @thm:apm-generating-function gives the rest, since the billiard map is injective: the reversed ball retraces the chord.
:::

So the measure $ds \, dp = \sin\alpha \, ds \, d\alpha$ is kept. In the round table $p$ is kept too, and each circle $p = c$ is an invariant circle. The orbits of the billiard map are the critical points of the length of closed polygons inscribed in $\Gamma$, by @eq:apm-euler-lagrange. Birkhoff found in this way, for all coprime $p$ and $q$ with $0 < p < q$, at least two orbits of period $q$ that wind $p$ times round the table [@birkhoff1927]. The polygon of the longest perimeter is one of them. We prove the case $q = 2$.

::: theorem thm:apm-billiard-two-periodic (Two orbits of period two)
Every table of @def:apm-billiard has at least two orbits of period $2$ that are not the same chord. If it has exactly two, they are its diameter and its narrowest chord.
:::

::: proof
An orbit of period $2$ bounces back and forth along a chord perpendicular to $\Gamma$ at both ends. A longest chord $\gamma(s_1)\gamma(s_2)$, which exists by compactness, is a critical point of $L$. So $\partial_1 L = \partial_2 L = 0$, both angles are $\pi/2$, and the chord is an orbit.

For the second orbit, let $u(\varphi) = (\cos\varphi, \sin\varphi)$ and let $x_\pm(\varphi)$ be the points of $\Gamma$ where $\pm\langle x, u(\varphi) \rangle$ is largest. The width $w(\varphi) = \langle x_+ - x_-, u \rangle$ is differentiable, and since $u$ is normal to $\Gamma$ at $x_\pm$, $w'(\varphi) = \langle x_+ - x_-, u'(\varphi) \rangle$. At a minimum of $w$, the chord $x_+ - x_-$ is perpendicular to $u'$, so parallel to $u$, and it is perpendicular to $\Gamma$ at both ends. The longest chord has the length $\max w$. If the two chords coincide, then $\min w = \max w$, the table has constant width, and every direction gives a chord of period $2$.
:::

## The ellipse

For the ellipse $x_1^2/a^2 + x_2^2/b^2 = 1$ with $a > b > 0$, let $A = \operatorname{diag}(1/a^2, 1/b^2)$. For a point $x$ of the ellipse and the unit velocity $v$ that leaves it, the Joachimsthal integral is $J = \langle Ax, v \rangle$. @exr:apm-joachimsthal proves that the billiard map keeps $J$. A **caustic** of a billiard is a curve that every chord of an orbit touches. @fig:apm-ellipse shows two orbits and their caustics.

::: figure fig:apm-ellipse {fig=n10-apm-ellipse panels=2 width=1.0}
Billiard orbits in the ellipse $x^2/4 + y^2 = 1$, $40$ chords each. (a) From the parameter $t = 0.3$ at the angle $0.9$: the chords wrap round a confocal ellipse, with $\lambda = 0.774$. (b) From $t = 1.2$ at the angle $0.8$: the chords pass between the foci $(\pm\sqrt3, 0)$ and touch a confocal hyperbola, with $\lambda = 1.856$.
:::

::: proposition prop:apm-ellipse-caustic (Caustics of the ellipse)
Let $\lambda = a^2 b^2 J^2$ for an orbit in the ellipse, with $\lambda \ne b^2$. Every chord of the orbit touches the conic $x_1^2/(a^2 - \lambda) + x_2^2/(b^2 - \lambda) = 1$, with the same foci as the table. It is an ellipse if $\lambda < b^2$ and a hyperbola if $b^2 < \lambda < a^2$.
:::

::: proof
The line with the unit normal $n$ and the distance $d$ from $0$ touches $x_1^2/c_1 + x_2^2/c_2 = 1$ exactly when $d^2 = c_1 n_1^2 + c_2 n_2^2$. For the line through $x$ with the direction $v$, $n = (-v_2, v_1)$ and $d = x_1 v_2 - x_2 v_1$. So it touches the conic with parameter $\lambda$ when $\lambda = b^2 v_1^2 + a^2 v_2^2 - d^2$. Put $y = (x_1/a, x_2/b)$, a unit vector, and $z = (b v_1, a v_2)$. Then $\langle y, z \rangle = abJ$ and $y_1 z_2 - y_2 z_1 = d$, and the identity $\langle y, z \rangle^2 + (y_1 z_2 - y_2 z_1)^2 = |y|^2 |z|^2$ gives $a^2 b^2 J^2 = b^2 v_1^2 + a^2 v_2^2 - d^2$. Since $J$ is the same for every chord, so is $\lambda$. The foci are at $\pm\sqrt{(a^2 - \lambda) - (b^2 - \lambda)}$, as for the table.
:::

In @fig:apm-billiard-phase the orbits with $\lambda < 1$ go round the table, and those with $\lambda > 1$ rock about the short axis. The ellipse has no chaotic orbits.

::: figure fig:apm-billiard-phase {fig=n10-apm-billiard-phase panels=1 width=1.0}
The phase cylinder of the billiard in $x^2/4 + y^2 = 1$, of length $9.688$, with $s$ measured from $(2, 0)$. The $16$ orbits leave $(0, 1)$ at the angles $k\pi/17$; each lies on a level set of $J$. The dots are the orbit of period $2$ on the short axis, which is elliptic; the hollow dots are the one on the long axis, which is hyperbolic.
:::

::: algorithm alg:apm-billiard (The billiard map)
1. input: a convex curve $c(t)$ of period $P$, a parameter $t$ and a unit velocity $v$ into the table
2. find the first $j$ with $c(t + jP/64)$ on or left of the ray from $c(t)$ along $v$, scanning $j = 1, \dots, 63$
3. bisect between the last two scanned parameters down to the last bit, giving $t'$
4. reflect: $v' \leftarrow 2\langle v, \tau \rangle \tau - v$ with $\tau$ the unit tangent at $t'$
5. output $t'$ modulo $P$ and $v'$
:::

The function `Bounce` follows the algorithm for any `Curve`, such as `Ellipse` and `Stadium`.

```go file=examples/N10/symplectic/symplectic.go region=billiard
x0, y0 := c.Point(t)
P := c.Period()
// side(s) > 0 while c(t+s) lies to the right of the ray, <= 0 after it
side := func(s float64) float64 {
    x, y := c.Point(t + s)
    return ((x-x0)*vy - (y-y0)*vx) / s
}
const scan = 64
lo, hi := 0.0, P
for j := 1; j < scan; j++ {
    if side(P*float64(j)/scan) <= 0 {
        hi = P * float64(j) / scan
        break
    }
    lo = P * float64(j) / scan
}
for i := 0; i < 200; i++ { // bisection down to the last bit
    mid := (lo + hi) / 2
    if mid <= lo || mid >= hi {
        break
    }
    if side(mid) > 0 {
        lo = mid
    } else {
        hi = mid
    }
}
t2 := math.Mod(t+(lo+hi)/2, P)
tx, ty := c.Tangent(t2)
n := math.Hypot(tx, ty)
tx, ty = tx/n, ty/n
d := vx*tx + vy*ty // reflect: keep the tangential part, reverse the normal part
return t2, 2*d*tx - vx, 2*d*ty - vy
```

For the orbit of @fig:apm-ellipse (a), $J = -0.439989324241$, and over $1000$ bounces it drifts by $3.5 \times 10^{-14}$. Then $\lambda = 0.774362$, and every chord meets the tangency test of the proof to $1.7 \times 10^{-13}$. For (b), $J = -0.681119179680$ drifts by $1.3 \times 10^{-14}$, and $\lambda = 1.855693$.

## The stadium

The boundary of the stadium is $C^1$ but not $C^2$, and its curvature is $0$ on the segments, so @def:apm-billiard does not cover it. Bounce works all the same. Bunimovich proved that the billiard map of the stadium is ergodic for the measure $ds \, dp$ [@bunimovich1979]: almost every orbit is spread over the whole phase cylinder, as in @fig:apm-stadium. Two orbits that start $10^{-10}$ apart separate by $1.81 \times 10^{-6}$, $0.125$, $1.71$ and $2.82$ after $10$, $20$, $30$ and $40$ bounces. Tabachnikov's book is a guide to billiards [@tabachnikov2005].

::: figure fig:apm-stadium {fig=n10-apm-stadium panels=2 width=1.0}
The stadium: two half circles of radius $1$ joined by segments of length $2$. (a) The first $30$ chords of an orbit from $s = 0.5$ at the angle $1.0$. (b) The cells of a grid of $120$ by $40$ on the phase cylinder that the same orbit visits in $20000$ bounces: more than $97$ per cent of them.
:::

::: check chk:apm-billiards
1. In the round table, which orbits are periodic? Which have dense orbits on the table?
2. Find $\lambda$ for an orbit of the ellipse whose first chord passes through a focus.
3. Why does the billiard map have no attracting fixed point?
:::
