---
title: Line integrals
---

A thin wire bent along a curve has a density that changes from point to point. Its mass is an integral along the curve with respect to length. A force that pushes a particle along a curve does work, and the work is an integral along the curve of the part of the force in the direction of motion. These are the two line integrals of this section: the first integrates a function, the second a vector field.

## Piecewise smooth curves

The boundary of a square is a closed curve with four corners, and at a corner it has no velocity. We want to integrate along such curves, so we allow finitely many corners.

::: definition def:piecewise-smooth-curve (Piecewise smooth curve)
A curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ is a **piecewise smooth curve** if it is continuous and there is a partition $a = t_0 < t_1 < \dots < t_k = b$ such that $\boldsymbol{\gamma}$ is of class $C^1$ on each interval $[t_{i-1}, t_i]$, with one-sided derivatives at the ends. We also say piecewise $C^1$. The curve is a **closed curve** if $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$.
:::

A curve of class $C^1$ is piecewise smooth with $k = 1$. A polygonal path, made of segments one after another, is piecewise smooth. The boundary of the square $[0, 1]^2$, run counterclockwise from $(0, 0)$, is the closed curve that goes along four segments, for example on $[0, 4]$ with $\boldsymbol{\gamma}(t) = (t, 0)$ for $0 \le t \le 1$, $\boldsymbol{\gamma}(t) = (1, t - 1)$ for $1 \le t \le 2$, and so on.

Two operations make new curves from old ones.

- The reversed curve of $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ is $-\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$, $(-\boldsymbol{\gamma})(t) = \boldsymbol{\gamma}(a + b - t)$. It has the same trace, and it runs from the end of $\boldsymbol{\gamma}$ to its start.
- If $\boldsymbol{\gamma}_1 \colon [a, b] \to \mathbb{R}^n$ ends where $\boldsymbol{\gamma}_2 \colon [c, d] \to \mathbb{R}^n$ starts, the joined curve $\boldsymbol{\gamma}_1 + \boldsymbol{\gamma}_2$ runs first along $\boldsymbol{\gamma}_1$, then along $\boldsymbol{\gamma}_2$. On $[a, b + d - c]$ it is $\boldsymbol{\gamma}_1(t)$ for $t \le b$ and $\boldsymbol{\gamma}_2(t - b + c)$ for $t \ge b$.

The reversed curve and the joined curve of piecewise smooth curves are piecewise smooth.

## The line integral of a function

Cut the wire into short pieces. A piece from $\boldsymbol{\gamma}(t_{i-1})$ to $\boldsymbol{\gamma}(t_i)$ has a length close to $\lVert \boldsymbol{\gamma}'(t_i) \rVert (t_i - t_{i-1})$ and a mass close to $f(\boldsymbol{\gamma}(t_i)) \lVert \boldsymbol{\gamma}'(t_i) \rVert (t_i - t_{i-1})$, where $f$ is the density. The sum of these masses is a Riemann sum of the integral in the next definition.

::: definition def:line-integral-scalar (Line integral with respect to arc length)
Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be piecewise smooth with the partition $t_0 < \dots < t_k$, and let $f$ be a continuous function on a set that contains the trace of $\boldsymbol{\gamma}$. The **line integral** of $f$ along $\boldsymbol{\gamma}$ with respect to arc length is
$$ \int_{\boldsymbol{\gamma}} f \, ds = \sum_{i=1}^{k} \int_{t_{i-1}}^{t_i} f(\boldsymbol{\gamma}(t)) \, \lVert \boldsymbol{\gamma}'(t) \rVert \, dt . $$ {#eq:li-scalar}
:::

Each integrand is continuous on its closed interval, so each integral exists. A finer partition, with more points where $\boldsymbol{\gamma}$ is smooth anyway, gives the same sum, because the integral over an interval is the sum of the integrals over its parts. For $f = 1$ the line integral is the length of $\boldsymbol{\gamma}$, by @thm:arc-length-integral on each piece. The symbol $ds = \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ is the element of arc length.

If $f \ge 0$, the line integral is the area of a fence. It stands on the trace of $\boldsymbol{\gamma}$ in the $(x, y)$-plane and reaches up to the graph of $f$ (@fig:li-fence). A strip of the fence of width $\Delta s$ and height $f$ has the area $f \, \Delta s$.

::: figure fig:li-fence {fig=n2-line-integral-fence width=0.6}
The line integral of a function with respect to arc length as the area of a fence. The fence stands on the quarter circle $\boldsymbol{\gamma}$ of radius 2 and reaches up to the height $f(x, y) = 1 + \frac{xy}{4}$. A thin strip of width $\Delta s$ has the area about $f \, \Delta s$. The area of the whole fence is $\pi + 1$ (@ex:li-fence).
:::

::: example ex:li-fence (The area of a fence)
Let $\boldsymbol{\gamma}(t) = (2\cos t, 2\sin t)$ for $0 \le t \le \frac{\pi}{2}$, and $f(x, y) = 1 + \frac{xy}{4}$. Then $\lVert \boldsymbol{\gamma}'(t) \rVert = \lVert (-2\sin t, 2\cos t) \rVert = 2$ and $f(\boldsymbol{\gamma}(t)) = 1 + \cos t \sin t$. So
$$ \int_{\boldsymbol{\gamma}} f \, ds = \int_0^{\pi/2} (1 + \cos t \sin t) \cdot 2 \, dt = \pi + 2 \Big[ \tfrac12 \sin^2 t \Big]_0^{\pi/2} = \pi + 1 . $$
:::

::: example ex:li-semicircle-wire (The centre of mass of a wire)
A wire of constant density lies along the upper half of the unit circle, $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$ for $0 \le t \le \pi$. Its centre of mass has the coordinates $\bar x = \frac{1}{L} \int_{\boldsymbol{\gamma}} x \, ds$ and $\bar y = \frac{1}{L} \int_{\boldsymbol{\gamma}} y \, ds$, where $L = \pi$ is the length. Here $\lVert \boldsymbol{\gamma}'(t) \rVert = 1$, so $\int_{\boldsymbol{\gamma}} y \, ds = \int_0^\pi \sin t \, dt = 2$ and $\bar y = \frac{2}{\pi} \approx 0.64$. By symmetry $\bar x = 0$. The centre of mass of the half disc is lower, at the height $\frac{4}{3\pi} \approx 0.42$, since a half disc has more of its mass near the axis.
:::

## The line integral of a vector field

A constant force $\mathbf{F}$ that moves a particle along the segment from $\mathbf{p}$ to $\mathbf{q}$ does the work $\mathbf{F} \cdot (\mathbf{q} - \mathbf{p})$. Only the part of the force along the motion counts. If the force changes and the path is curved, cut the curve at times $t_0 < t_1 < \dots < t_m$. On a short piece the force is almost constant, and the displacement is $\boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \approx \boldsymbol{\gamma}'(t_i)(t_i - t_{i-1})$. So the work is close to
$$ \sum_{i=1}^m \mathbf{F}(\boldsymbol{\gamma}(t_i)) \cdot \big( \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \big) \approx \sum_{i=1}^m \mathbf{F}(\boldsymbol{\gamma}(t_i)) \cdot \boldsymbol{\gamma}'(t_i) \, (t_i - t_{i-1}) , $$
a Riemann sum of the integral of $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.

::: definition def:line-integral-vector (Line integral of a vector field)
Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be piecewise smooth with the partition $t_0 < \dots < t_k$, and let $\mathbf{F}$ be a continuous vector field on an open set $U$ that contains the trace of $\boldsymbol{\gamma}$. The line integral of $\mathbf{F}$ along $\boldsymbol{\gamma}$ is
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \sum_{i=1}^{k} \int_{t_{i-1}}^{t_i} \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt . $$ {#eq:li-vector}
If $\mathbf{F}$ is a force, the line integral is the work of $\mathbf{F}$ along $\boldsymbol{\gamma}$.
:::

We write $\int_a^b \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt$ for the sum when no confusion is possible. In the plane, with $\mathbf{F} = (P, Q)$ and $\boldsymbol{\gamma} = (x, y)$, the integrand is $P x' + Q y'$, and we write
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} P \, dx + Q \, dy = \int_a^b \big( P(\boldsymbol{\gamma}(t)) \, x'(t) + Q(\boldsymbol{\gamma}(t)) \, y'(t) \big) \, dt . $$ {#eq:li-plane}
The symbols $dx$ and $dy$ stand for $x'(t) \, dt$ and $y'(t) \, dt$. In space we write $\int_{\boldsymbol{\gamma}} P \, dx + Q \, dy + R \, dz$ in the same way.

The two line integrals are related. If $\boldsymbol{\gamma}$ is regular, its unit tangent is $\mathbf{T} = \boldsymbol{\gamma}' / \lVert \boldsymbol{\gamma}' \rVert$, and $\mathbf{F}(\boldsymbol{\gamma}) \cdot \boldsymbol{\gamma}' = (\mathbf{F} \cdot \mathbf{T}) \lVert \boldsymbol{\gamma}' \rVert$. So
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot \mathbf{T} \, ds , $$ {#eq:li-tangential}
the line integral with respect to arc length of the tangential part of $\mathbf{F}$.

The method for a line integral of a vector field has four steps.

1. Write the curve as $\boldsymbol{\gamma}(t)$, $a \le t \le b$, piece by piece if it has corners.
2. Compute the velocity $\boldsymbol{\gamma}'(t)$.
3. Put $\boldsymbol{\gamma}(t)$ into $\mathbf{F}$ and form the dot product $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.
4. Integrate this function of $t$ from $a$ to $b$, and add the pieces.

If step 4 has no antiderivative in closed form, a computer can do it with Simpson's rule (@def:simpson-rule). The Go function below takes the field, the curve and its velocity, and applies the rule to the integrand of step 3.

```go file=examples/N2/lineint/lineint.go region=simpson
g := func(t float64) float64 {
    F, v := f(gamma(t)), dgamma(t)
    return F.X*v.X + F.Y*v.Y
}
h := (b - a) / float64(n)
s := g(a) + g(b)
for k := 1; k < n; k++ {
    w := 2.0
    if k%2 == 1 {
        w = 4
    }
    s += w * g(a+float64(k)*h)
}
return s * h / 3
```

::: example ex:li-opening (The work in the opening figure)
In @fig:li-work-along-curve, $\mathbf{F}(x, y) = (y + 0.4, \, 0.6)$ and $\boldsymbol{\gamma}(t) = (t, \sin t)$ for $0 \le t \le 2\pi$. Then $\boldsymbol{\gamma}'(t) = (1, \cos t)$ and $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = \sin t + 0.4 + 0.6 \cos t$. The integrals of $\sin t$ and $\cos t$ over a full period are 0, so
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} (\sin t + 0.4 + 0.6\cos t) \, dt = 0.8\pi \approx 2.51 . $$
The integrand is negative between its two zeros near $t = 2.95$ and $t = 5.39$, the dashed part of the curve.
:::

::: example ex:li-circle (Around the unit circle)
Let $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$ for $0 \le t \le 2\pi$, so $\boldsymbol{\gamma}'(t) = (-\sin t, \cos t)$. For the rotation field $(-y, x)$ the integrand is $\sin^2 t + \cos^2 t = 1$, and
$$ \int_{\boldsymbol{\gamma}} -y \, dx + x \, dy = 2\pi . $$
For the radial field $(x, y)$ the integrand is $-\cos t \sin t + \sin t \cos t = 0$, and the line integral is 0. The rotation field pushes along the circle all the time, and the radial field is orthogonal to it.
:::

::: example ex:li-two-paths (Two paths with the same ends)
Let $\mathbf{F}(x, y) = (y^2, x)$. Along the segment $\boldsymbol{\gamma}_1(t) = (t, t)$ from $(0, 0)$ to $(1, 1)$,
$$ \int_{\boldsymbol{\gamma}_1} y^2 \, dx + x \, dy = \int_0^1 (t^2 + t) \, dt = \frac13 + \frac12 = \frac56 . $$
Along the parabola $\boldsymbol{\gamma}_2(t) = (t, t^2)$ between the same points, $dx = dt$ and $dy = 2t \, dt$, so
$$ \int_{\boldsymbol{\gamma}_2} y^2 \, dx + x \, dy = \int_0^1 (t^4 + 2t^2) \, dt = \frac15 + \frac23 = \frac{13}{15} . $$
The two values differ. In general a line integral depends on the path, not only on its ends. @sec:li-conservative finds the fields for which it depends only on the ends.
:::

The next rules follow from the rules of the integral in one variable.

::: proposition prop:li-rules (Rules of the line integral)
Let $\mathbf{F}$ and $\mathbf{G}$ be continuous vector fields on an open set $U$, let $c \in \mathbb{R}$, and let $\boldsymbol{\gamma}$, $\boldsymbol{\gamma}_1$ and $\boldsymbol{\gamma}_2$ be piecewise smooth curves in $U$.

1. $\int_{\boldsymbol{\gamma}} (\mathbf{F} + c\mathbf{G}) \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} + c \int_{\boldsymbol{\gamma}} \mathbf{G} \cdot d\mathbf{r}$.
2. If $\boldsymbol{\gamma}_1$ ends where $\boldsymbol{\gamma}_2$ starts, then $\int_{\boldsymbol{\gamma}_1 + \boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}_1} \mathbf{F} \cdot d\mathbf{r} + \int_{\boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r}$.
3. If $\lVert \mathbf{F} \rVert \le M$ on the trace of $\boldsymbol{\gamma}$ and $L$ is the length of $\boldsymbol{\gamma}$, then $\big| \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} \big| \le M L$.
:::

::: proof
Part 1 is the linearity of the integral on each piece. For part 2, the joined curve on $[a, b + d - c]$ is $\boldsymbol{\gamma}_1$ on $[a, b]$ and $t \mapsto \boldsymbol{\gamma}_2(t - b + c)$ on $[b, b + d - c]$. The integral over the second interval is the integral of $\boldsymbol{\gamma}_2$ over $[c, d]$ after the shift $u = t - b + c$, which has $du = dt$. For part 3, the Cauchy-Schwarz inequality gives $|\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)| \le M \lVert \boldsymbol{\gamma}'(t) \rVert$. Integrate on each piece and add. The sum of the integrals of $\lVert \boldsymbol{\gamma}' \rVert$ is $L$ by @thm:arc-length-integral.
:::

::: lean prop:li-rules
:::

## Curves given by points

A GPS track or the output of a drawing program gives a curve as a list of points $\mathbf{p}_0, \mathbf{p}_1, \dots, \mathbf{p}_m$, with no formula. Then we replace the curve by the polygonal path through the points and use the field at the middle of each chord:
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} \approx \sum_{k=0}^{m-1} \mathbf{F}\Big( \frac{\mathbf{p}_k + \mathbf{p}_{k+1}}{2} \Big) \cdot (\mathbf{p}_{k+1} - \mathbf{p}_k) . $$ {#eq:li-polyline}
This is the midpoint rule on each chord. In Go:

```go file=examples/N2/lineint/lineint.go region=polyline
s := 0.0
for k := 0; k+1 < len(p); k++ {
    d := Vec{p[k+1].X - p[k].X, p[k+1].Y - p[k].Y}
    m := Vec{(p[k].X + p[k+1].X) / 2, (p[k].Y + p[k+1].Y) / 2}
    F := f(m)
    s += F.X*d.X + F.Y*d.Y
}
return s
```

For the rotation field and $m$ equally spaced points on the unit circle, the rule gives exactly $m \sin(2\pi/m)$, because each chord is orthogonal to the radius through its midpoint. For $m = 10, 100, 1000$ the errors are about $-0.41$, $-0.0041$ and $-0.000041$. Ten times more points give a hundred times smaller error, as for the midpoint rule in one variable. @exr:li-compute uses the same function for winding numbers.

::: pitfall pit:li-ds-or-dr
The two line integrals have different elements. In $\int_{\boldsymbol{\gamma}} f \, ds$ the element is $ds = \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$, with a norm and no direction. In $\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$ the element is the vector $d\mathbf{r} = \boldsymbol{\gamma}'(t) \, dt$, with no norm. A common error is to put $\lVert \boldsymbol{\gamma}' \rVert$ into the second integral, or to leave it out of the first.
:::

::: check chk:li-integrals
1. Compute $\int_{\boldsymbol{\gamma}} x \, ds$ along the segment from $(0, 0)$ to $(3, 4)$.
2. Compute $\int_{\boldsymbol{\gamma}} y \, dx - x \, dy$ around the unit circle, run counterclockwise once.
3. Compute the work of $\mathbf{F}(x, y, z) = (x, y, z)$ along the helix $(\cos t, \sin t, t)$ for $0 \le t \le 2\pi$.
:::
