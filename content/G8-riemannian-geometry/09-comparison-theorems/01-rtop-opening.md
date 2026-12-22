---
title: Hinges in the model planes
---

## The model planes

For $k \in \mathbb{R}$ let $M_k^2$ be the sphere of radius $\frac{1}{\sqrt{k}}$ if $k > 0$, the plane $\mathbb{R}^2$ if $k = 0$, and the hyperbolic plane with its metric multiplied by $\frac{1}{|k|}$ if $k < 0$. It is complete and simply connected and has the constant curvature $k$. Around each point its metric is $dr^2 + \mathrm{sn}_k(r)^2 d\theta^2$, with $\mathrm{sn}_k$ from @eq:rmet-sn. Let $D_k = \frac{\pi}{\sqrt{k}}$ for $k > 0$ and $D_k = \infty$ otherwise. This is the diameter of $M_k^2$. We use two more functions:
$$ \mathrm{cs}_k = \mathrm{sn}_k' , \qquad \mathrm{md}_k(r) = \int_0^r \mathrm{sn}_k(s) \, ds . $$ {#eq:rtop-md}
So $\mathrm{cs}_1 = \cos$, $\mathrm{cs}_0 = 1$, $\mathrm{cs}_{-1} = \cosh$. Further $\mathrm{md}_1(r) = 1 - \cos r$, $\mathrm{md}_0(r) = \frac{r^2}{2}$ and $\mathrm{md}_{-1}(r) = \cosh r - 1$. Integrate $\mathrm{sn}_k'' = -k \, \mathrm{sn}_k$. The result is
$$ \mathrm{cs}_k' = -k \, \mathrm{sn}_k , \qquad \mathrm{cs}_k + k \, \mathrm{md}_k = 1 . $$ {#eq:rtop-cs}
Since $\mathrm{sn}_k > 0$ on $(0, D_k)$, the function $\mathrm{md}_k$ increases strictly on $[0, D_k]$.

::: definition def:rtop-hinge (Hinge)
A **geodesic hinge** in a Riemannian manifold is a pair of geodesics $\gamma \colon [0, a] \to M$ and $c \colon [0, b] \to M$ of unit speed from one point $q$. Its angle is the angle $\alpha \in [0, \pi]$ between $\gamma'(0)$ and $c'(0)$, and its end distance is $d(\gamma(a), c(b))$. For $0 \le a, b \le D_k$ let $\operatorname{side}_k(a, b, \alpha)$ be the end distance of a hinge in $M_k^2$ with the sides $a$, $b$ and the angle $\alpha$.
:::

The number $\operatorname{side}_k(a, b, \alpha)$ does not depend on the hinge: rotations of $M_k^2$ about a point act transitively on the directions there, and isometries act transitively on the points (@prop:rmet-models-symmetric).

::: proposition prop:rtop-cosines (Law of cosines)
Let $0 \le a, b \le D_k$ and $\alpha \in [0, \pi]$. Then $c = \operatorname{side}_k(a, b, \alpha)$ satisfies
$$ \mathrm{md}_k(c) = \mathrm{md}_k(a - b) + \mathrm{sn}_k(a) \, \mathrm{sn}_k(b) \, (1 - \cos\alpha) . $$ {#eq:rtop-cosines}
Let $0 < a, b < D_k$. As $\alpha$ goes from $0$ to $\pi$, $c$ increases strictly from $|a - b|$ to $\min(a + b, 2D_k - a - b)$.
:::

::: proof
Let $k = 1$ and let $q$ be a unit vector. By @prop:rgeo-model-geodesics the ends are $x = \cos a \, q + \sin a \, u$ and $y = \cos b \, q + \sin b \, w$, with unit vectors $u, w \perp q$ and $\langle u, w \rangle = \cos\alpha$. So
$$ \cos c = \langle x, y \rangle = \cos a \cos b + \sin a \sin b \cos\alpha = \cos(a - b) - \sin a \sin b \, (1 - \cos\alpha) . $$
This is the claim. For $k = -1$ use $\cosh c = -\langle x, y \rangle$ in $\mathbb{R}^{n,1}$, with the same computation. For $k = 0$ it is the law of cosines of the plane, divided by $2$. If we multiply the metric by $\frac{1}{|k|}$, then lengths are multiplied by $|k|^{-1/2}$, and both sides of @eq:rtop-cosines by $\frac{1}{|k|}$. This gives the other $k$.

The right side increases strictly with $\alpha$, and so does $c$. For $\alpha = 0$ we get $c = |a - b|$. For $\alpha = \pi$ the right side is $\mathrm{md}_k(a + b)$, by the addition formula. If $a + b \le D_k$, then $c = a + b$. Otherwise $c = 2D_k - a - b$, since $\mathrm{md}_k$ is symmetric about $D_k$ for $k > 0$.
:::

So for given sides $a, b \in (0, D_k)$ each number $c$ with $|a - b| \le c \le \min(a + b, 2D_k - a - b)$ belongs to one angle, which we call $\angle_k(a, b, c)$. It is the angle opposite the side $c$ in the triangle of $M_k^2$ with the sides $a, b, c$.

Now let the end of the side $b$ move. For fixed $a$ and $\alpha$ the function $\hat{y}(t) = \mathrm{md}_k(\operatorname{side}_k(a, t, \alpha))$ is
$$ \hat{y}(t) = \mathrm{md}_k(a - t) + \mathrm{sn}_k(a) (1 - \cos\alpha) \, \mathrm{sn}_k(t) . $$ {#eq:rtop-model-side}
By @eq:rtop-cs it is the solution of
$$ \hat{y}'' + k \hat{y} = 1 , \qquad \hat{y}(0) = \mathrm{md}_k(a) , \qquad \hat{y}'(0) = -\mathrm{sn}_k(a) \cos\alpha . $$ {#eq:rtop-model-ode}
So in the model plane the distance from a point, measured by $\mathrm{md}_k$ along a geodesic, satisfies a linear equation with constant coefficients. The proof of Toponogov's theorem compares with this equation.

## A program for all $k$

For small sides @eq:rtop-cosines is a difference of almost equal numbers. The equation $\mathrm{md}_k(r) = 2 \, \mathrm{sn}_k(\frac{r}{2})^2$ removes this: it gives
$$ \mathrm{sn}_k(\tfrac{c}{2})^2 = \mathrm{sn}_k(\tfrac{a - b}{2})^2 + \mathrm{sn}_k(a) \, \mathrm{sn}_k(b) \sin^2 \tfrac{\alpha}{2} . $$ {#eq:rtop-half}
We solve it for the angle with $\mathrm{sn}_k(x)^2 - \mathrm{sn}_k(y)^2 = \mathrm{sn}_k(x + y) \, \mathrm{sn}_k(x - y)$.

::: algorithm alg:rtop-model (Hinges and triangles in the model planes)
Input: $k$, and two sides $a$, $b$ with the angle $\alpha$, or three sides $a$, $b$, $c$.

1. For the third side compute $s = \mathrm{sn}_k(\frac{c}{2})$ from @eq:rtop-half, and invert $\mathrm{sn}_k$ on $[0, \frac{D_k}{2}]$.
2. For the angle opposite $c$ compute $\sin^2 \frac{\alpha}{2} = \dfrac{\mathrm{sn}_k(\frac{c + a - b}{2}) \, \mathrm{sn}_k(\frac{c - a + b}{2})}{\mathrm{sn}_k(a) \, \mathrm{sn}_k(b)}$.
:::

```go file=examples/G8/comparison/model.go region=model

// Sn returns sn_k(t): sin(rt)/r for k = r^2, sinh(rt)/r for k = -r^2, and t for k = 0.
func Sn(k, t float64) float64 {
    switch r := math.Sqrt(math.Abs(k)); {
    case k > 0:
        return math.Sin(r*t) / r
    case k < 0:
        return math.Sinh(r*t) / r
    }
    return t
}

// Side returns the distance of the ends of the hinge with the sides a, b and the angle g in the plane of curvature k.
// For k > 0 the sides are at most pi/sqrt(k).
func Side(k, a, b, g float64) float64 {
    u, v := Sn(k, (a-b)/2), math.Sin(g/2)
    s := math.Sqrt(u*u + Sn(k, a)*Sn(k, b)*v*v) // s = Sn(k, c/2)
    switch r := math.Sqrt(math.Abs(k)); {
    case k > 0:
        return 2 / r * math.Asin(min(1, r*s))
    case k < 0:
        return 2 / r * math.Asinh(r*s)
    }
    return 2 * s
}

// Angle returns the angle opposite the side c of the triangle with the sides a, b, c in the plane of curvature k.
func Angle(k, a, b, c float64) float64 {
    q := Sn(k, (c+a-b)/2) * Sn(k, (c-a+b)/2) / (Sn(k, a) * Sn(k, b))
    return 2 * math.Asin(math.Sqrt(max(0, min(1, q))))
}
```

::: example ex:rtop-hinges (The hinge with the sides $1$, $1$ and the angle $60°$)
The program gives the end distances $0.86851$, $1$ and $1.11633$ for $k = 1, 0, -1$, as in @fig:rtop-opening. For the triangle with three sides $1$ it gives the angles $69.465°$, $60°$ and $52.643°$. So positive curvature brings the ends of a hinge together, and makes the angles of a triangle large.
:::

Suppose now that we know only that $K \ge k$ on a manifold. Is the end distance of each hinge at most the one in $M_k^2$? For short sides this is a statement about Jacobi fields. For long sides it is not clear, because Jacobi fields know nothing of cut points. We begin with near geodesics.

::: check chk:rtop-opening
1. Find $\operatorname{side}_1(\frac{\pi}{2}, \frac{\pi}{2}, \alpha)$ and $\operatorname{side}_1(\pi, t, \alpha)$.
2. Compute $\angle_0(3, 4, 5)$. Is $\angle_1$ of the sides $0.3$, $0.4$, $0.5$ larger or smaller?
3. Verify @eq:rtop-model-ode for $k = 0$ with the law of cosines.
:::
