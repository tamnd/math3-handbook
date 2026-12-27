---
title: Curvature and torsion in any parameter
---

N2 defined the Frenet frame, the curvature and the torsion for a curve by arc length (@def:frenet-frame and @def:torsion). Most curves are not given by arc length. The helix is an exception, and even for the twisted cubic $(t, t^2, t^3)$ the arc length is an integral with no closed form. So we need formulas in the parameter that the curve comes with. N2 found the curvature in any parameter (@prop:curvature-plane-formula) and left the torsion to an exercise. This section proves both formulas together, with the frame.

## The setting

In this book a curve is a map $\boldsymbol{\gamma} : I \to \mathbb{R}^3$ on an open interval $I$, of class $C^3$ unless we say more, and [[regular-curve|regular]]: $\boldsymbol{\gamma}'(t) \ne \mathbf{0}$ for all $t$. We write $v = \lVert \boldsymbol{\gamma}' \rVert$ for its speed. By @thm:arc-length-parametrization the arc length $s(t) = \int_{t_0}^t v(u)\,du$ has the derivative $v > 0$, so it has an inverse, and $\boldsymbol{\beta}(s) = \boldsymbol{\gamma}(t(s))$ is a unit speed curve with the same image. The frame, the curvature and the torsion of $\boldsymbol{\gamma}$ at $t$ are those of $\boldsymbol{\beta}$ at $s(t)$. Primes on $\boldsymbol{\gamma}$ and on functions of $t$ mean derivatives in $t$.

The chain rule gives $d/dt = v\,d/ds$. So the Frenet equations @eq:cur-frenet, written in $t$, carry a factor $v$:
$$ \mathbf{T}' = v\kappa\mathbf{N} , \qquad \mathbf{N}' = -v\kappa\mathbf{T} + v\tau\mathbf{B} , \qquad \mathbf{B}' = -v\tau\mathbf{N} . $$ {#eq:scv-frenet-t}

## The formulas

::: theorem thm:scv-any-parameter (Frame, curvature and torsion in any parameter) {lean="none: Lean defines the frame, the curvature and the torsion by these formulas, so it does not prove that they agree with the frame, the curvature and the torsion of the arc length parameter"}
Let $\boldsymbol{\gamma}$ be a regular curve of class $C^3$ with speed $v$. Its curvature is positive at $t$ if and only if $\boldsymbol{\gamma}'(t) \times \boldsymbol{\gamma}''(t) \ne \mathbf{0}$. At such a point
$$ \mathbf{T} = \frac{\boldsymbol{\gamma}'}{v} , \qquad \mathbf{B} = \frac{\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''}{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert} , \qquad \mathbf{N} = \mathbf{B} \times \mathbf{T} , $$ {#eq:scv-frame-any}
$$ \kappa = \frac{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert}{v^3} , \qquad \tau = \frac{\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''')}{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2} . $$ {#eq:scv-kappa-tau-any}
:::

::: proof
Since $\boldsymbol{\gamma}' = v\mathbf{T}$, the product rule and @eq:scv-frenet-t give
$$ \boldsymbol{\gamma}'' = v'\mathbf{T} + v\mathbf{T}' = v'\mathbf{T} + v^2\kappa\mathbf{N} . $$
So $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = vv'\,\mathbf{T} \times \mathbf{T} + v^3\kappa\,\mathbf{T} \times \mathbf{N} = v^3\kappa\mathbf{B}$, because $\mathbf{T} \times \mathbf{T} = \mathbf{0}$. This vector is $\mathbf{0}$ exactly when $\kappa = 0$, and otherwise its length is $v^3\kappa$ and its direction is $\mathbf{B}$. That gives $\kappa$, $\mathbf{B}$, and $\mathbf{N} = \mathbf{B} \times \mathbf{T}$, since $\mathbf{T}, \mathbf{N}, \mathbf{B}$ is a positive orthonormal basis. We differentiate once more and use @eq:scv-frenet-t again:
$$ \boldsymbol{\gamma}''' = (v'' - v^3\kappa^2)\mathbf{T} + \big(v v'\kappa + (v^2\kappa)'\big)\mathbf{N} + v^3\kappa\tau\,\mathbf{B} . $$
The determinant with the columns $\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}'''$ is the triple product $(\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'') \cdot \boldsymbol{\gamma}'''$ (@prop:triple-product). Only the $\mathbf{B}$ part of $\boldsymbol{\gamma}'''$ counts, and the product is $v^3\kappa \cdot v^3\kappa\tau = v^6\kappa^2\tau$. Division by $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2 = v^6\kappa^2$ gives $\tau$.
:::

The proof also explains the shape of the formulas. The velocity points along $\mathbf{T}$. The acceleration $\boldsymbol{\gamma}''$ has a tangential part $v'\mathbf{T}$, which only changes the speed, and a normal part $v^2\kappa\mathbf{N}$, the centripetal acceleration of a car that takes a bend of radius $1/\kappa$ at speed $v$. The plane of $\boldsymbol{\gamma}'$ and $\boldsymbol{\gamma}''$ is the plane in which the curve bends, and only the third derivative can leave it.

## Examples

::: example ex:scv-twisted-cubic (The twisted cubic)
For $\boldsymbol{\gamma}(t) = (t, t^2, t^3)$,
$$ \boldsymbol{\gamma}' = (1, 2t, 3t^2) , \qquad \boldsymbol{\gamma}'' = (0, 2, 6t) , \qquad \boldsymbol{\gamma}''' = (0, 0, 6) , \qquad \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (6t^2, -6t, 2) . $$
So $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2 = 4(9t^4 + 9t^2 + 1)$ and $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''') = 12$. By @thm:scv-any-parameter,
$$ \kappa(t) = \frac{2\sqrt{9t^4 + 9t^2 + 1}}{(1 + 4t^2 + 9t^4)^{3/2}} , \qquad \tau(t) = \frac{3}{9t^4 + 9t^2 + 1} . $$
At $t = 0$ the frame is the standard basis, $\kappa = 2$ and $\tau = 3$. The torsion is positive everywhere, largest at $t = 0$, and tends to $0$ as $|t| \to \infty$, where the curve becomes nearly flat. @fig:scv-twisted-cubic shows the curve with its shadows on the coordinate planes.
:::

::: figure fig:scv-twisted-cubic {fig=g3-scv-twisted-cubic width=0.6}
The twisted cubic $(t, t^2, t^3)$ for $|t| \le 1.1$ and its three shadows: the parabola $y = x^2$ on the floor, the cubic $z = x^3$ on the back wall and the cusp $z^2 = y^3$ on the side wall. @sec:scv-canonical shows that every curve with $\kappa > 0$ and $\tau \ne 0$ has these three shadows near each point.
:::

::: example ex:scv-viviani (Viviani's curve)
The curve $\boldsymbol{\gamma}(t) = (1 + \cos t, \sin t, 2\sin(t/2))$, $0 \le t \le 4\pi$, of @fig:scv-opening lies on the sphere $x^2 + y^2 + z^2 = 4$, since $(1 + \cos t)^2 + \sin^2 t = 2 + 2\cos t = 4 - 4\sin^2(t/2)$. It also lies on the cylinder $(x - 1)^2 + y^2 = 1$, so it is the intersection of a sphere and a cylinder that touches it from inside. Its derivatives are
$$ \begin{gathered} \boldsymbol{\gamma}' = (-\sin t, \cos t, \cos\tfrac{t}{2}) , \\ \boldsymbol{\gamma}'' = (-\cos t, -\sin t, -\tfrac12\sin\tfrac{t}{2}) , \\ \boldsymbol{\gamma}''' = (\sin t, -\cos t, -\tfrac14\cos\tfrac{t}{2}) . \end{gathered} $$
A computation gives $v^2 = 1 + \cos^2(t/2) = (3 + \cos t)/2$, $\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2 = (13 + 3\cos t)/8$ and $\det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''') = \frac34\cos(t/2)$. So
$$ \kappa(t) = \frac{\sqrt{13 + 3\cos t}}{(3 + \cos t)^{3/2}} , \qquad \tau(t) = \frac{6\cos(t/2)}{13 + 3\cos t} . $$
At $t = 0$, $\kappa = 1/2$ and $\tau = 3/8$. The curvature is never smaller than $1/2$, the curvature of a great circle of the sphere. @sec:scv-special shows that this holds for every curve on a sphere of radius 2.
:::

The numbers in these examples are what the program of @sec:scv-numeric checks first. @alg:scv-frame is @thm:scv-any-parameter written as steps.

::: algorithm alg:scv-frame (The Frenet frame from three derivatives)
Input: the derivatives $\mathbf{d}_1 = \boldsymbol{\gamma}'(t)$, $\mathbf{d}_2 = \boldsymbol{\gamma}''(t)$, $\mathbf{d}_3 = \boldsymbol{\gamma}'''(t)$ and a tolerance $\varepsilon > 0$.

1. Set $v = \lVert \mathbf{d}_1 \rVert$ and $\mathbf{c} = \mathbf{d}_1 \times \mathbf{d}_2$. If $v \le \varepsilon$ or $\lVert \mathbf{c} \rVert \le \varepsilon v^2$, stop: the frame is not defined at $t$.
2. Set $\mathbf{T} = \mathbf{d}_1/v$, $\mathbf{B} = \mathbf{c}/\lVert \mathbf{c} \rVert$ and $\mathbf{N} = \mathbf{B} \times \mathbf{T}$.
3. Set $\kappa = \lVert \mathbf{c} \rVert/v^3$ and $\tau = (\mathbf{c} \cdot \mathbf{d}_3)/\lVert \mathbf{c} \rVert^2$, and return $\mathbf{T}, \mathbf{N}, \mathbf{B}, \kappa, \tau$.
:::

::: lean alg:scv-frame
:::

```go file=examples/G3/frenet/frenet.go region=frame
// FrameOf returns the Frenet frame, the curvature and the torsion at a point where the curve has the derivatives
// d1, d2 and d3. The second result is false when d1 x d2 is 0 (to the tolerance eps), so that the frame is not
// defined there.
func FrameOf(d1, d2, d3 Vec, eps float64) (Frame, bool) {
    v := d1.Norm()
    c := d1.Cross(d2)
    cn := c.Norm()
    if v <= eps || cn <= eps*v*v {
        return Frame{}, false
    }
    t := d1.Scale(1 / v)
    b := c.Scale(1 / cn)
    n := b.Cross(t)
    kappa := cn / (v * v * v)
    tau := c.Dot(d3) / (cn * cn)
    return Frame{T: t, N: n, B: b, Kappa: kappa, Tau: tau}, true
}
```

When only the curve itself is given, as a function, the derivatives can come from central differences: $\boldsymbol{\gamma}'(t) \approx (\boldsymbol{\gamma}(t + h) - \boldsymbol{\gamma}(t - h))/(2h)$ and similar quotients for the second and third derivatives, each with an error of order $h^2$. The function `Derivatives` of the package does this. With $h = 10^{-3}$ it finds $\kappa$ and $\tau$ of the twisted cubic and of Viviani's curve to five decimals.

## Torsion zero, and a warning

The numerator of $\tau$ is $0$ when $\boldsymbol{\gamma}'$, $\boldsymbol{\gamma}''$ and $\boldsymbol{\gamma}'''$ lie in a plane. By @prop:cur-torsion-zero-planar, a curve with $\kappa > 0$ and $\tau = 0$ everywhere lies in a plane, and @exr:scv-planar-det asks for the same statement with the determinant. The condition $\kappa > 0$ cannot be dropped.

::: example ex:scv-flat-pieces (Torsion zero but not plane)
Let $\boldsymbol{\gamma}(t) = (t, e^{-1/t^2}, 0)$ for $t > 0$, $\boldsymbol{\gamma}(0) = \mathbf{0}$ and $\boldsymbol{\gamma}(t) = (t, 0, e^{-1/t^2})$ for $t < 0$. The function $e^{-1/t^2}$, extended by $0$ at $t = 0$, has all derivatives $0$ at $0$. So $\boldsymbol{\gamma}$ is of class $C^\infty$ and regular, and $\boldsymbol{\gamma}'' (0) = \mathbf{0}$. For $t > 0$ the curve lies in the plane $z = 0$, and for $t < 0$ in the plane $y = 0$. So its torsion is $0$ at every $t \ne 0$, but the whole curve lies in no plane. The frame jumps at $t = 0$: $\mathbf{N}$ is $(0, 1, 0)$ on one side and $(0, 0, 1)$ on the other.
:::

So every theorem about the frame in this chapter assumes $\kappa > 0$. A point with $\kappa = 0$ is an inflection point of the curve, and there the frame may not extend continuously.

::: check chk:scv-any-parameter
1. Find $\kappa$ and $\tau$ of the helix $(2\cos t, 2\sin t, t)$ from @thm:scv-any-parameter, and compare with @ex:cur-helix-frenet.
2. Why is $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$ unchanged in direction, but not in length, when the curve is run at double speed, $t \mapsto \boldsymbol{\gamma}(2t)$?
3. The curve $(\cos t, \sin t, \cos 2t)$ lies on the cylinder $x^2 + y^2 = 1$. Find its torsion at $t = \pi/4$.
:::
