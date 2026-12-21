---
title: Lengths and angles
---

The length of a curve on a surface and the angle of two curves are measured in $\mathbb{R}^3$. In a chart both come from $E$, $F$ and $G$, and no other knowledge of the chart is needed.

## Lengths of curves

Let $\boldsymbol{\alpha}(t) = \mathbf{x}(u(t), v(t))$, $a \le t \le b$, be a curve in the image of a chart. By @eq:rsf-velocity its velocity is $\boldsymbol{\alpha}' = u'\,\mathbf{x}_u + v'\,\mathbf{x}_v$, so @eq:ffm-efg gives its speed.

::: definition def:ffm-length (Length of a curve on a surface)
The length of the curve $\boldsymbol{\alpha}$ on $S$ is its [[arc-length|arc length]] in $\mathbb{R}^3$,
$$ L(\boldsymbol{\alpha}) = \int_a^b \lVert \boldsymbol{\alpha}'(t) \rVert \, dt = \int_a^b \sqrt{E\,u'^2 + 2F\,u'v' + G\,v'^2} \, dt , $$ {#eq:ffm-length}
with $E$, $F$, $G$ taken at $(u(t), v(t))$.
:::

::: lean def:ffm-length
:::

The first integral does not mention a chart, so the second one gives the same number in each chart that contains the curve. A curve that leaves the image of one chart is cut into pieces, and the lengths of the pieces are added. For a meridian $\theta = \theta_0$ of the sphere from latitude $\varphi_0$ to $\varphi_1$, @eq:ffm-sphere gives $\int_{\varphi_0}^{\varphi_1} \sqrt{G}\,d\varphi = \varphi_1 - \varphi_0$. For a parallel $\varphi = \varphi_0$ the length is $\cos\varphi_0$ times the change of longitude.

## Angles

The inner product of two tangent vectors $\mathbf{w}_i = a_i\,\mathbf{x}_u + b_i\,\mathbf{x}_v$ is
$$ \langle \mathbf{w}_1, \mathbf{w}_2 \rangle = E\,a_1 a_2 + F\,(a_1 b_2 + a_2 b_1) + G\,b_1 b_2 . $$ {#eq:ffm-inner}
Two regular curves on $S$ that pass through $\mathbf{p}$ with the velocities $\mathbf{w}_1$ and $\mathbf{w}_2$ meet at the [[angle|angle]] $\vartheta \in [0, \pi]$ with
$$ \cos\vartheta = \frac{\langle \mathbf{w}_1, \mathbf{w}_2 \rangle}{\lVert \mathbf{w}_1 \rVert \, \lVert \mathbf{w}_2 \rVert} . $$ {#eq:ffm-angle}
@fig:ffm-angles shows this angle in the tangent plane. The coordinate curves $v = \text{const}$ and $u = \text{const}$ have the velocities $\mathbf{x}_u$ and $\mathbf{x}_v$. So they meet at the angle with $\cos\vartheta = F/\sqrt{EG}$, and they are [[orthogonal|orthogonal]] at each point exactly when $F = 0$. All the charts of @sec:ffm-definition have $F = 0$. On a surface of revolution the meridians and the parallels meet at right angles.

::: figure fig:ffm-angles {fig=g3-ffm-angles width=0.75}
Two curves on a surface through a point $\mathbf{p}$, their velocities $\mathbf{w}_1$, $\mathbf{w}_2$ in the tangent plane $T_{\mathbf{p}}S$, and the angle $\vartheta$ between them.
:::

## Loxodromes

A ship that holds a fixed compass course crosses each meridian at the same angle. Its path on the sphere is a **loxodrome**, a curve that meets all the meridians at a fixed angle $\beta$. The cases $\beta = 0$ and $\beta = \pi/2$ give the meridians and the parallels, and we take $0 < \beta < \pi/2$.

::: proposition prop:ffm-loxodrome (The equation of a loxodrome)
In the chart @eq:rsf-spherical a loxodrome with the angle $\beta$ is a curve
$$ \theta = \theta_0 + \tan\beta \, \psi(\varphi) , \qquad \psi(\varphi) = \ln\tan\Big( \frac{\pi}{4} + \frac{\varphi}{2} \Big) , \qquad -\frac{\pi}{2} < \varphi < \frac{\pi}{2} , $$ {#eq:ffm-loxodrome}
or its mirror image $\theta = \theta_0 - \tan\beta\,\psi(\varphi)$.
:::

::: proof
The curve is not a parallel, so we can use the latitude as its parameter, $\varphi \mapsto (\theta(\varphi), \varphi)$. Its velocity is $\theta'\,\mathbf{x}_\theta + \mathbf{x}_\varphi$, and the meridian through the point has the velocity $\mathbf{x}_\varphi$. By @eq:ffm-sphere and @eq:ffm-angle,
$$ \cos\beta = \frac{1}{\sqrt{\cos^2\varphi\,\theta'^2 + 1}} , \qquad \text{so} \qquad \cos\varphi \, \lvert \theta' \rvert = \tan\beta . $$
The function $\theta'$ is continuous and never $0$, so it has one sign. With the sign $+$ we get $\theta' = \tan\beta / \cos\varphi$. The derivative of $\psi$ is
$$ \psi'(\varphi) = \frac{1}{2\sin(\pi/4 + \varphi/2)\cos(\pi/4 + \varphi/2)} = \frac{1}{\sin(\pi/2 + \varphi)} = \frac{1}{\cos\varphi} , $$
so $\theta - \tan\beta\,\psi$ is constant. The sign $-$ gives the mirror image.
:::

As $\varphi \to \pi/2$ the function $\psi(\varphi)$ tends to $\infty$. So the loxodrome turns around the north pole infinitely often, as @fig:ffm-loxodrome shows, and the same holds at the south pole. Its length is finite all the same: @exr:ffm-loxodrome-length shows that it is $\pi/\cos\beta$ from pole to pole. The function $\psi$ is the height on Mercator's chart, and @sec:ffm-conformal shows that the chart turns each loxodrome into a straight line.

::: figure fig:ffm-loxodrome {fig=g3-ffm-loxodrome width=1.0}
Left: the loxodrome with $\beta = 75^\circ$ on the sphere, crossing the meridians at a fixed angle and turning around both poles. Right: the view from above the north pole.
:::

## Lengths by computer

When $E$, $F$, $G$ have no closed form, a program computes them from the chart and then the integral @eq:ffm-length.

::: algorithm alg:ffm-coefficients (Coefficients and lengths)
Input: a chart $\mathbf{x}$, a curve $t \mapsto (u(t), v(t))$ on $[a, b]$, a number $n$ of steps and a step $h$.

1. At a point $(u, v)$, compute $\mathbf{x}_u$ and $\mathbf{x}_v$ by central differences as in @alg:rsf-surface, and return $E = \mathbf{x}_u \cdot \mathbf{x}_u$, $F = \mathbf{x}_u \cdot \mathbf{x}_v$, $G = \mathbf{x}_v \cdot \mathbf{x}_v$.
2. For the midpoints $t_i$ of $n$ equal steps of $[a, b]$, compute $u'(t_i)$, $v'(t_i)$ by central differences and the speed $\sqrt{E u'^2 + 2F u'v' + G v'^2}$.
3. Return the sum of the speeds times $(b - a)/n$.
:::

::: lean alg:ffm-coefficients
:::

```go file=examples/G3/surface/form.go region=coefficients
// FirstForm returns the coefficients E = x_u.x_u, F = x_u.x_v and G = x_v.x_v at (u, v), from the central
// differences of Partials with the step h.
func FirstForm(x Patch, u, v, h float64) (e, f, g float64) {
    xu, xv := Partials(x, u, v, h)
    return xu.Dot(xu), xu.Dot(xv), xv.Dot(xv)
}
```

```go file=examples/G3/surface/form.go region=length
// CurveLength returns the length of the curve t -> x(u(t), v(t)) for a <= t <= b by the midpoint rule with n
// steps, with the integrand sqrt(E u'^2 + 2F u'v' + G v'^2) and u', v' by central differences.
func CurveLength(x Patch, c func(t float64) (u, v float64), a, b float64, n int, h float64) float64 {
    dt := (b - a) / float64(n)
    sum := 0.0
    for i := 0; i < n; i++ {
        t := a + (float64(i)+0.5)*dt
        u, v := c(t)
        u1, v1 := c(t + h)
        u0, v0 := c(t - h)
        du, dv := (u1-u0)/(2*h), (v1-v0)/(2*h)
        e, f, g := FirstForm(x, u, v, h)
        sum += math.Sqrt(e*du*du + 2*f*du*dv + g*dv*dv)
    }
    return sum * dt
}
```

The tests of the package compare the coefficients with @eq:ffm-sphere on the sphere and with @prop:ffm-revolution on the torus, to $10^{-8}$. The loxodrome with $\beta = \pi/3$ between the latitudes $\pm 1.4$ has the length $2.8/\cos\beta = 5.6$, and $4000$ steps give it to $10^{-5}$.

::: check chk:ffm-lengths-angles
1. On the torus of @prop:ffm-revolution, find the length of the parallel $v = v_0$ and of the meridian $u = u_0$.
2. At which angle does the curve $\theta = \varphi$ on the sphere cross the equator?
:::
