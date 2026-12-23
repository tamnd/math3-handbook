---
title: The Schwarz-Christoffel formula
---

The map $z \mapsto z^{\alpha}$ opens or closes the angle at $0$, and keeps the rays $(0, \infty)$ and $(-\infty, 0)$ straight. Its derivative is $\alpha z^{\alpha - 1}$, and the argument of $z^{\alpha - 1}$ jumps by $(\alpha - 1)\pi$ when $z$ passes $0$ along the real axis. A product of such factors, one for each corner, gives a function whose derivative has a constant argument on each interval of the real axis, and so maps each interval onto a segment. This is the idea of the formula of Schwarz and Christoffel.

## The formula

Let $P$ be a bounded polygon with the vertices $w_1, \dots, w_n$ in the counterclockwise order, and let $(1 - \alpha_k)\pi$ be the interior angle at $w_k$, with $-1 < \alpha_k < 1$. So $\alpha_k \pi$ is the angle by which the boundary turns at $w_k$, and $\sum_k \alpha_k = 2$, since the boundary turns once around.

::: theorem thm:conf-schwarz-christoffel (Schwarz-Christoffel formula) {lean="none: the formula of Schwarz and Christoffel is not in Mathlib; the proof is long"}
Let $f$ be a conformal map of $\mathbb{H}$ onto the interior of $P$ that extends continuously to the real axis, with $f(x_k) = w_k$ at real points $x_1 < x_2 < \dots < x_n$, and with $f(\infty)$ on a side of $P$. Then there are constants $A \ne 0$ and $B$ with
$$ f(z) = A \int_0^z \prod_{k=1}^n (\zeta - x_k)^{-\alpha_k} \, d\zeta + B , $$ {#eq:conf-schwarz-christoffel}
where each power is the branch on $\mathbb{H}$ with the argument of $\zeta - x_k$ in $(0, \pi)$.
:::

::: proof (Sketch)
On each interval $(x_k, x_{k+1})$ the map $f$ is real-analytic up to the axis and takes its values on the side $[w_k, w_{k+1}]$. The reflection principle of Chapter 8 extends $f$ across the interval to a holomorphic function, with $f' \ne 0$ there, and the extensions across the different intervals differ by Euclidean motions of the plane. Their effect cancels in the function $g = \frac{f''}{f'}$, which is therefore holomorphic on $\mathbb{C}$ except at the points $x_k$. Near $x_k$, the map $f(z) = w_k + (z - x_k)^{1 - \alpha_k} h(z)$ opens the angle $\pi$ to the angle $(1 - \alpha_k)\pi$, with $h$ holomorphic and $h(x_k) \ne 0$. So $g$ has a simple pole at $x_k$ with the residue $-\alpha_k$. Near $\infty$ the map is conformal from a half disc at $\infty$ onto a half disc on a side, and there $g(z) = -\frac{2}{z} + O(\frac{1}{z^2})$ tends to $0$. So $g(z) + \sum_k \frac{\alpha_k}{z - x_k}$ is an entire function that tends to $0$ at $\infty$, and it is $0$ by Liouville's theorem. Then
$$ \frac{f''(z)}{f'(z)} = -\sum_{k=1}^n \frac{\alpha_k}{z - x_k} , $$
which integrates to $f'(z) = A \prod_k (z - x_k)^{-\alpha_k}$, and one more integration gives @eq:conf-schwarz-christoffel.
:::

The **Schwarz-Christoffel formula** gives the form of the map, but not the numbers $x_k$, the prevertices. Three of them can be chosen freely, since an automorphism of $\mathbb{H}$ sends three real points to any three real points in the same order (@prop:conf-half-plane-automorphisms). The other $n - 3$ are fixed by the shape of $P$, and must be found by solving equations for the side lengths. This is the parameter problem. For a triangle there is no parameter problem, and for a rectangle the symmetry reduces it to one number. The formula also holds when a vertex is at $\infty$ or when $f(\infty)$ is a vertex, with the factor of that vertex left out.

The existence of a conformal map of $\mathbb{H}$ onto $P$ is the Riemann mapping theorem of Chapter 10, together with the extension to the boundary that Chapter 10 states. Conversely, one can check directly that each integral @eq:conf-schwarz-christoffel with $\sum \alpha_k = 2$ maps $\mathbb{H}$ onto the interior of a polygon when the side lengths come out right.

## The rectangle

Let $0 < k < 1$, and take the four prevertices $-\frac1k, -1, 1, \frac1k$ with all $\alpha_j = \frac12$. The formula becomes
$$ f(z) = \int_0^z \frac{d\zeta}{\sqrt{1 - \zeta^2} \sqrt{1 - k^2 \zeta^2}} , $$ {#eq:conf-rectangle}
with principal square roots, which are holomorphic on $\mathbb{H}$. On $[0, 1]$ the integrand is positive. On $(1, \frac1k)$ the factor $\sqrt{1 - \zeta^2}$ is $-i \sqrt{\zeta^2 - 1}$ when $\zeta$ comes from $\mathbb{H}$, so the integrand is $\frac{i}{\sqrt{(\zeta^2 - 1)(1 - k^2 \zeta^2)}}$, and $f$ moves upwards. On $(\frac1k, \infty)$ the integrand is negative, and $f$ moves to the left. With
$$ K = \int_0^1 \frac{dt}{\sqrt{(1 - t^2)(1 - k^2 t^2)}} , \qquad K' = \int_1^{1/k} \frac{dt}{\sqrt{(t^2 - 1)(1 - k^2 t^2)}} , $$ {#eq:conf-k}
the corners are $f(\pm 1) = \pm K$ and $f(\pm \frac1k) = \pm K + i K'$, and $f(\infty) = i K'$. So $f$ maps $\mathbb{H}$ onto the rectangle with these corners. The numbers $K$ and $K'$ are the complete elliptic integrals of the first kind of the modulus $k$ and of $k' = \sqrt{1 - k^2}$. @fig:conf-schwarz-christoffel shows the map for $k = \frac12$.

::: figure fig:conf-schwarz-christoffel {fig=n5-conf-schwarz-christoffel width=0.66 panels=2}
(a) The upper half plane with the prevertices $\pm 1$ and $\pm 2$, half circles $|z| = r$ and rays from $0$. (b) Their images under @eq:conf-rectangle with $k = \frac12$: curves in the rectangle with the corners $\pm K$ and $\pm K + i K'$, where $K = 1.6858$ and $K' = 2.1565$. The half circle $|z| = \sqrt{1/k} = \sqrt2$ goes to the segment from $K + \frac{i}{2} K'$ to $-K + \frac{i}{2} K'$.
:::

## Computing the map

The integrals @eq:conf-k have square root singularities at the ends. The substitution $t = \sin u$ removes the one in $K$:
$$ K = \int_0^{\pi/2} \frac{du}{\sqrt{1 - k^2 \sin^2 u}} . $$
For $K'$ the substitution $t = 1 + (\frac1k - 1) \sin^2 u$ removes both, and gives the integrand $\frac{2}{k \sqrt{(t + 1)(\frac1k + t)}}$ on $[0, \frac{\pi}{2}]$. Both integrands are smooth and periodic, and Simpson's rule converges fast. Chapter 13 computes $K$ by the arithmetic-geometric mean, $K = \frac{\pi}{2 M(1, k')}$, and the program uses this value as a check.

::: algorithm alg:conf-schwarz-christoffel (The map onto a rectangle)
1. given $0 < k < 1$, a number $n$ of Simpson steps and points $z_1, \dots, z_m$ in $\overline{\mathbb{H}}$
2. set $K$ and $K'$ to the Simpson sums of the two integrals in $u$ on $[0, \frac{\pi}{2}]$
3. check $K$ against $\frac{\pi}{2 M(1, \sqrt{1 - k^2})}$ and $K'$ against $\frac{\pi}{2 M(1, k)}$
4. for $j = 1, \dots, m$
5. | set $f(z_j)$ to the Simpson sum of @eq:conf-rectangle along the segment $[0, z_j]$
6. return $K$, $K'$ and the values $f(z_j)$
:::

```go file=examples/N5/mobius/mobius.go region=sides
first := Simpson(func(u float64) float64 {
    s := math.Sin(u)
    return 1 / math.Sqrt(1-k*k*s*s)
}, 0, math.Pi/2, n)
second := Simpson(func(u float64) float64 {
    s := math.Sin(u)
    t := 1 + (1/k-1)*s*s
    return 2 / (k * math.Sqrt((t+1)*(1/k+t)))
}, 0, math.Pi/2, n)
return first, second
```

For $k = \frac{1}{\sqrt2}$ the two integrals agree, and the rectangle is a square with the side $2K = 3.7081$. The tests check this, check that $f(1000 i)$ is close to $i K'$, and check the symmetry $f(-\bar z) = -\overline{f(z)}$, which comes from the symmetry of the rectangle in the imaginary axis.

::: check chk:conf-schwarz-christoffel
1. Which polygon is the image of $\mathbb{H}$ under $\int_0^z \zeta^{-1/2} (\zeta - 1)^{-1/2} \, d\zeta$, with the factor at $\infty$ left out?
2. For a triangle with the angles $\frac{\pi}{2}, \frac{\pi}{4}, \frac{\pi}{4}$, write down the numbers $\alpha_k$ and check that they add up to $2$.
3. Show that $f'(z)$ in @eq:conf-rectangle is purely imaginary on $(1, \frac1k)$.
:::
