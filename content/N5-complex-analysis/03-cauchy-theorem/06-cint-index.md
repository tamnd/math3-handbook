---
title: The index of a curve
---

The integral of $1/(z - a)$ along a closed curve is $2\pi i$ times an integer. The integer counts how often the curve turns around $a$, and it is the [[winding-number]] of N2, Chapter 12. In complex analysis it is called the index.

## The definition

::: definition def:cint-index (Index of a closed curve)
Let $\gamma$ be a closed piecewise smooth curve, and let $a \in \mathbb{C} \setminus \gamma^*$. The **index of a closed curve** $\gamma$ about $a$ is
$$ n(\gamma, a) = \frac{1}{2\pi i} \oint_\gamma \frac{dz}{z - a} . $$ {#eq:cint-index}
:::

::: lean def:cint-index
:::

By @prop:cint-circle-powers, $n(C(a, r), a) = 1$. The curve $a + r e^{ikt}$ on $[0, 2\pi]$, for an integer $k$, has the index $k$ about $a$. The reversed curve has the opposite index, and the index of a joined closed curve is the sum of the indices, by @prop:cint-reparametrization.

Write $z - a = X + iY$ along the curve. Then $\frac{dz}{z - a} = \frac{X \, dX + Y \, dY}{X^2 + Y^2} + i \, \frac{X \, dY - Y \, dX}{X^2 + Y^2}$. The real part is the gradient of $\log |z - a|$, so its integral along a closed curve is $0$ by @thm:gradient-theorem. The imaginary part is the angle field of N2 with the centre $a$ (@def:angle-field). Hence
$$ n(\gamma, a) = w(\gamma, a) , $$ {#eq:cint-index-winding}
where $w$ is the winding number of @def:winding-number, and the index is an integer by @thm:winding-integer. The proof below does not need N2.

## Three properties

::: theorem thm:cint-index-integer (Properties of the index) {lean="none: Mathlib has no winding number of a closed curve in the plane"}
Let $\gamma$ be a closed piecewise smooth curve.

1. For each $a \notin \gamma^*$, the index $n(\gamma, a)$ is an integer.
2. The function $a \mapsto n(\gamma, a)$ is constant on each component of the open set $\mathbb{C} \setminus \gamma^*$.
3. It is $0$ on the unbounded component of $\mathbb{C} \setminus \gamma^*$.
:::

::: proof
Part 1. Let $\gamma \colon [\alpha, \beta] \to \mathbb{C}$, and let
$$ h(t) = \int_\alpha^t \frac{\gamma'(s)}{\gamma(s) - a} \, ds , \qquad \varphi(t) = e^{-h(t)} \big( \gamma(t) - a \big) . $$
The function $h$ is continuous, and $h' = \gamma'/(\gamma - a)$ on each smooth piece. There
$$ \varphi'(t) = e^{-h(t)} \big( -h'(t) (\gamma(t) - a) + \gamma'(t) \big) = 0 . $$
So $\varphi$ is constant on each piece, and, being continuous, it is constant on $[\alpha, \beta]$. Then $e^{-h(\beta)} (\gamma(\beta) - a) = \gamma(\alpha) - a$. Since $\gamma(\beta) = \gamma(\alpha) \ne a$, we get $e^{h(\beta)} = 1$. By @thm:cps-exp-periodic, $h(\beta) \in 2\pi i \mathbb{Z}$, and $h(\beta) = 2\pi i \, n(\gamma, a)$.

Part 2. The set $V = \mathbb{C} \setminus \gamma^*$ is open, since $\gamma^*$ is compact. Let $a \in V$ and let $\delta$ be the distance from $a$ to $\gamma^*$, which is positive. For $|b - a| < \delta/2$ and $z \in \gamma^*$ we have $|z - b| > \delta/2$, and
$$ \Big| \frac{1}{z - b} - \frac{1}{z - a} \Big| = \frac{|b - a|}{|z - b| \, |z - a|} \le \frac{2 |b - a|}{\delta^2} . $$
By the length estimate, $|n(\gamma, b) - n(\gamma, a)| \le \frac{L(\gamma)}{2\pi} \cdot \frac{2|b - a|}{\delta^2}$. So the index is a continuous function on $V$ with integer values. A component $E$ of $V$ is connected (@thm:mcon-components). If the index took two values on $E$, it would take a value between them that is no integer (@cor:mcon-ivt). So it is constant on $E$.

Part 3. Let $\gamma^* \subseteq D(0, R)$. The set $\{ |a| > R \}$ is connected and lies in $V$, so it lies in one component, the unbounded one. Every other component lies in $D(0, R)$. For $|a| > R$ we have $|z - a| \ge |a| - R$ on $\gamma^*$, and
$$ |n(\gamma, a)| \le \frac{L(\gamma)}{2\pi (|a| - R)} \to 0 \qquad (|a| \to \infty) . $$
An integer that is constant on the component and tends to $0$ is $0$.
:::

Up to the constant $\log(\gamma(\alpha) - a)$, the function $h$ in the proof is a logarithm of $\gamma(t) - a$ that changes continuously along the curve. Its imaginary part is a continuous choice of the angle, and its total change is $2\pi$ times the index. @fig:cint-index shows a curve and the indices of the components of its complement.

::: figure fig:cint-index {fig=n5-cint-index width=0.5}
The curve $\gamma(t) = e^{2it} + 0.8 \, e^{it}$, $0 \le t \le 2\pi$, which turns twice around $0$. Its complement has three components. The index is $2$ on the small inner loop that contains $0$, $1$ on the region between the loops, and $0$ on the unbounded component. The shading grows darker with the index.
:::

::: example ex:cint-index-circle (The index of a circle)
For the circle $C(c, r)$ the open disc $D(c, r)$ is a connected subset of the complement, and it contains $c$. So $n(C(c, r), a) = n(C(c, r), c) = 1$ for $|a - c| < r$. The set $|a - c| > r$ is the unbounded component, where the index is $0$. Hence $\oint_{C(c, r)} \frac{dz}{z - a} = 2\pi i$ for each $a$ inside the circle, not only for its centre.
:::

For a simple closed curve, the Jordan curve theorem (@thm:jordan-curve) says that the complement has exactly two components. The index is then $0$ outside and $1$ or $-1$ inside, a fact that this volume does not need. For the curves in our examples, the index can be read from a picture. Draw a ray from $a$ that crosses the curve at finitely many points, never along a tangent. Count the crossings where the curve passes from right to left, seen from $a$, as $+1$, and the others as $-1$. The sum is the index.

## The index of a polygon

For a closed polygon $[v_0, v_1, \dots, v_{m-1}, v_0]$ that does not pass through $a$, the index can be computed without an integral. Along the segment $[v_j, v_{j+1}]$ the angle of $z - a$ changes by less than $\pi$ in absolute value. So the change is the principal argument
$$ \theta_j = \operatorname{Arg} \frac{v_{j+1} - a}{v_j - a} \in (-\pi, \pi) . $$
The index is $\frac{1}{2\pi} \sum_j \theta_j$, which is an integer.

::: algorithm alg:cint-index (Index of a polygon by turning angles)
1. given the corners $v_0, \dots, v_{m-1}$ of a closed polygon and a point $a$
2. set $s = 0$
3. for $j = 0, 1, \dots, m - 1$, with $v_m = v_0$
4. | if $a$ lies on $[v_j, v_{j+1}]$, stop with an error
5. | add $\operatorname{Arg} \big( (v_{j+1} - a)/(v_j - a) \big)$ to $s$
6. return the integer nearest to $s / 2\pi$
:::

The loop takes the principal argument with `cmplx.Phase`.

```go file=examples/N5/contour/contour.go region=index
total := 0.0
for j := 0; j < n; j++ {
    p, q := v[j]-a, v[(j+1)%n]-a
    if onSegment(p, q) {
        return 0, ErrOnCurve
    }
    total += cmplx.Phase(q / p)
}
return int(math.Round(total / (2 * math.Pi))), nil
```

The rounding at the end removes the rounding errors of the sum. A curve can be replaced by a polygon through many of its points. If the polygon stays close to the curve, at a distance less than that of $a$ from the curve, the two have the same index, by @exr:cint-close-curves. For the curve of @fig:cint-index, a polygon with $400$ corners gives the indices $2$, $1$ and $0$ at the points $0$, $1.2$ and $3$.

::: check chk:cint-index
1. Find $n(\gamma, 0)$ for $\gamma(t) = 2e^{-3it}$, $0 \le t \le 2\pi$.
2. Let $\gamma = C(0, 1)$. Compute $\oint_\gamma \frac{dz}{z - \frac12}$ and $\oint_\gamma \frac{dz}{z - 2}$ without a parametrization.
3. For the square polygon $[1, i, -1, -i, 1]$ and $a = 0$, list the four angles $\theta_j$ of @alg:cint-index.
:::
