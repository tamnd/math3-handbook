---
title: Arc length
---

How long is a curve? For a segment the answer is the distance between its ends. For a polygon we add the lengths of its sides. For a curve that bends we approximate it by polygons whose corners lie on the curve, and we take the best approximation.

## Inscribed polygons

Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be a curve, and let $P$ be a partition $a = t_0 < t_1 < \dots < t_m = b$ of $[a, b]$ as in N1 (@def:mesh). The points $\boldsymbol{\gamma}(t_0), \dots, \boldsymbol{\gamma}(t_m)$ are the corners of a polygon inscribed in the curve, and its length is
$$ \ell(\boldsymbol{\gamma}, P) = \sum_{i=1}^{m} \lVert \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \rVert . $$ {#eq:cur-polygon-length}

If we add a point $u$ between $t_{i-1}$ and $t_i$, the side from $\boldsymbol{\gamma}(t_{i-1})$ to $\boldsymbol{\gamma}(t_i)$ becomes two sides through $\boldsymbol{\gamma}(u)$. By the triangle inequality the two new sides are together at least as long as the old one. So a refinement $Q$ of $P$, a partition that contains all the points of $P$, gives $\ell(\boldsymbol{\gamma}, Q) \ge \ell(\boldsymbol{\gamma}, P)$. Finer polygons hug the curve more closely and are longer, as in @fig:cur-inscribed-polygons.

::: figure fig:cur-inscribed-polygons {fig=n2-inscribed-polygons width=0.95}
Polygons inscribed in one arch of the cycloid @eq:cur-cycloid, with 2, 4 and 8 sides of equal parameter steps. Their lengths are about 7.45, 7.82 and 7.95. Each refinement makes the polygon longer, and the lengths increase to the arc length 8 of @ex:cur-cycloid-length.
:::

::: definition def:arc-length (Arc length)
The **arc length** of a curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ is
$$ L(\boldsymbol{\gamma}) = \sup_P \ell(\boldsymbol{\gamma}, P) , $$
the supremum over all partitions $P$ of $[a, b]$. The curve is **rectifiable** if $L(\boldsymbol{\gamma})$ is finite.
:::

::: lean def:arc-length
:::

The partition $\{a, b\}$ gives $L(\boldsymbol{\gamma}) \ge \lVert \boldsymbol{\gamma}(b) - \boldsymbol{\gamma}(a) \rVert$: no curve is shorter than the segment between its ends. For the segment $\boldsymbol{\gamma}(t) = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$ on $[0, 1]$, each side of an inscribed polygon is the part $(t_i - t_{i-1})\lVert \mathbf{q} - \mathbf{p} \rVert$ of the segment. So each $\ell(\boldsymbol{\gamma}, P)$ equals $\lVert \mathbf{q} - \mathbf{p} \rVert$, and this is the length.

::: proposition prop:cur-length-additive (Arc length adds up)
Let $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ be a curve and let $a < c < b$. Then the length of $\boldsymbol{\gamma}$ on $[a, b]$ is the sum of its lengths on $[a, c]$ and on $[c, b]$.
:::

::: proof
A partition $P_1$ of $[a, c]$ and a partition $P_2$ of $[c, b]$ together form a partition $P$ of $[a, b]$ with $\ell(\boldsymbol{\gamma}, P) = \ell(\boldsymbol{\gamma}, P_1) + \ell(\boldsymbol{\gamma}, P_2)$. We take the supremum over $P_1$ and then over $P_2$, and get that the length on $[a, b]$ is at least the sum. For the other inequality, let $P$ be a partition of $[a, b]$ and add the point $c$ to it. This does not make the polygon shorter, and the new partition splits into partitions $P_1$ of $[a, c]$ and $P_2$ of $[c, b]$. So $\ell(\boldsymbol{\gamma}, P)$ is at most the sum of the two lengths, and so is its supremum.
:::

::: lean prop:cur-length-additive
:::

## The length of a smooth curve

For a curve of class $C^1$ the length is an integral. We need one inequality first. The integral of a continuous function $\mathbf{f} \colon [a, b] \to \mathbb{R}^n$ is the vector of the integrals of its coordinates, $\int_a^b \mathbf{f} = \big( \int_a^b f_1, \dots, \int_a^b f_n \big)$. It is linear, and the fundamental theorem of N1 (@thm:ftc-second) gives $\int_a^b \boldsymbol{\gamma}' = \boldsymbol{\gamma}(b) - \boldsymbol{\gamma}(a)$ for a curve of class $C^1$, coordinate by coordinate.

::: lemma lem:cur-integral-norm (The norm of an integral)
For a continuous $\mathbf{f} \colon [a, b] \to \mathbb{R}^n$,
$$ \Big\lVert \int_a^b \mathbf{f}(t) \, dt \Big\rVert \le \int_a^b \lVert \mathbf{f}(t) \rVert \, dt . $$
:::

::: proof
Let $\mathbf{v} = \int_a^b \mathbf{f}$. If $\mathbf{v} = \mathbf{0}$ there is nothing to prove. Otherwise the linearity of the integral and the Cauchy-Schwarz inequality @eq:rn-cauchy-schwarz give
$$ \lVert \mathbf{v} \rVert^2 = \mathbf{v} \cdot \int_a^b \mathbf{f} = \int_a^b \mathbf{v} \cdot \mathbf{f}(t) \, dt \le \int_a^b \lVert \mathbf{v} \rVert \, \lVert \mathbf{f}(t) \rVert \, dt = \lVert \mathbf{v} \rVert \int_a^b \lVert \mathbf{f}(t) \rVert \, dt , $$
where the inequality between the integrals is the monotonicity of the integral (@thm:integral-properties). We divide by $\lVert \mathbf{v} \rVert > 0$.
:::

::: lean lem:cur-integral-norm
:::

::: theorem thm:arc-length-integral (Arc length as an integral)
A curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ of class $C^1$ is rectifiable, and its length is the integral of its speed:
$$ L(\boldsymbol{\gamma}) = \int_a^b \lVert \boldsymbol{\gamma}'(t) \rVert \, dt . $$ {#eq:cur-arc-length}
:::

::: proof
Write $I = \int_a^b \lVert \boldsymbol{\gamma}' \rVert$. The integral exists, since the speed is continuous (@thm:continuous-integrable).

First, $L(\boldsymbol{\gamma}) \le I$. Let $P$ be a partition. On each piece, the fundamental theorem and @lem:cur-integral-norm give
$$ \lVert \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \rVert = \Big\lVert \int_{t_{i-1}}^{t_i} \boldsymbol{\gamma}'(t) \, dt \Big\rVert \le \int_{t_{i-1}}^{t_i} \lVert \boldsymbol{\gamma}'(t) \rVert \, dt . $$
The sum over $i$ gives $\ell(\boldsymbol{\gamma}, P) \le I$. This holds for each $P$, so $L(\boldsymbol{\gamma}) \le I$, and the curve is rectifiable.

Next, $L(\boldsymbol{\gamma}) \ge I$. Let $\varepsilon > 0$. The velocity $\boldsymbol{\gamma}'$ is continuous on the compact set $[a, b]$, so it is uniformly continuous by @thm:uniform-continuity-rn. Take $\delta > 0$ such that $\lVert \boldsymbol{\gamma}'(t) - \boldsymbol{\gamma}'(u) \rVert < \varepsilon$ when $|t - u| < \delta$. Let $P$ be a partition of mesh less than $\delta$, and write $\Delta t_i = t_i - t_{i-1}$. On the piece $[t_{i-1}, t_i]$ we write $\boldsymbol{\gamma}'(t) = \boldsymbol{\gamma}'(t_i) + (\boldsymbol{\gamma}'(t) - \boldsymbol{\gamma}'(t_i))$ and integrate:
$$ \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) = \Delta t_i \, \boldsymbol{\gamma}'(t_i) + \int_{t_{i-1}}^{t_i} \big( \boldsymbol{\gamma}'(t) - \boldsymbol{\gamma}'(t_i) \big) \, dt . $$
By @lem:cur-integral-norm the last integral has norm at most $\varepsilon \Delta t_i$. So the reverse triangle inequality gives $\lVert \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \rVert \ge \lVert \boldsymbol{\gamma}'(t_i) \rVert \Delta t_i - \varepsilon \Delta t_i$. We add over $i$:
$$ L(\boldsymbol{\gamma}) \ge \ell(\boldsymbol{\gamma}, P) \ge \sum_{i=1}^{m} \lVert \boldsymbol{\gamma}'(t_i) \rVert \, \Delta t_i - \varepsilon (b - a) . $$
The sum is a Riemann sum of the speed (@def:riemann-sum). As the mesh of $P$ tends to 0 it tends to $I$ (@thm:riemann-sums-converge), and the inequality stays true for each such $P$. So $L(\boldsymbol{\gamma}) \ge I - \varepsilon(b - a)$ for each $\varepsilon > 0$, and $L(\boldsymbol{\gamma}) \ge I$.
:::

::: lean thm:arc-length-integral
:::

The formula @eq:cur-arc-length says that distance is the integral of speed. For a moving point this is what we expect: in a short time $dt$ the point moves about $\lVert \boldsymbol{\gamma}'(t) \rVert \, dt$. The proof also explains why polygons work. A short chord is almost the velocity times the time step, and the error goes to 0 with the mesh because the velocity is uniformly continuous.

::: example ex:cur-cycloid-length (Lengths of a helix, a cycloid and a graph)
1. One turn of the helix $(r\cos t, r\sin t, ct)$, $0 \le t \le 2\pi$, has the constant speed $\sqrt{r^2 + c^2}$, so its length is $2\pi\sqrt{r^2 + c^2}$. If we cut a cylinder along a line and roll it flat, the turn becomes the hypotenuse of a right triangle with legs $2\pi r$ and $2\pi c$.
2. One arch of the cycloid @eq:cur-cycloid has the speed $2\sin(t/2)$ for $0 \le t \le 2\pi$, so its length is
$$ \int_0^{2\pi} 2\sin\tfrac{t}{2} \, dt = \Big[ -4\cos\tfrac{t}{2} \Big]_0^{2\pi} = 8 . $$
The arch is 8 times the radius of the wheel, a little more than the distance $2\pi$ that the wheel rolls.
3. The graph of $f \in C^1([a, b])$ is the curve $(t, f(t))$ with speed $\sqrt{1 + f'(t)^2}$, so its length is $\int_a^b \sqrt{1 + f'(t)^2} \, dt$. For $f(t) = \tfrac{2}{3} t^{3/2}$ on $[0, 3]$ the speed is $\sqrt{1 + t}$, and the length is $\big[ \tfrac{2}{3}(1 + t)^{3/2} \big]_0^3 = \tfrac{14}{3}$.
:::

Few integrals of a speed have a closed form. The ellipse $(2\cos t, \sin t)$ has the speed $\sqrt{4\sin^2 t + \cos^2 t}$, and its length $9.6884482205\dots$ is an elliptic integral that has no expression by elementary functions. Then we compute the length with a quadrature rule of N1, or with inscribed polygons.

::: algorithm alg:arc-length (Arc length by polygons and by Simpson's rule)
1. given a curve $\boldsymbol{\gamma}$ on $[a, b]$, its speed $v = \lVert \boldsymbol{\gamma}' \rVert$ and an even number $m$
2. set $h = (b - a)/m$, $p = 0$ and $\mathbf{x} = \boldsymbol{\gamma}(a)$
3. for $i = 1, \ldots, m$
4. | set $\mathbf{y} = \boldsymbol{\gamma}(a + ih)$, add $\lVert \mathbf{y} - \mathbf{x} \rVert$ to $p$, and set $\mathbf{x} = \mathbf{y}$
5. set $s$ to Simpson's rule for $v$ on $[a, b]$ with $m$ panels (@alg:simpson)
6. return the polygon length $p$ and the integral $s$
:::

The polygon length $p$ is always at most the true length. For a curve of class $C^2$ its error falls like $h^2$, since a chord of a piece of length $h$ is shorter than the piece by an amount of order $h^3$. Simpson's rule on a smooth speed has an error of order $h^4$. For the ellipse the Go test prints $m$, the polygon length and its error, then Simpson's value and its error:

```text
m=8  9.4498195444  2.4e-01  9.7646514975  7.6e-02
m=16  9.6263503568  6.2e-02  9.6913221492  2.9e-03
m=32  9.6728923825  1.6e-02  9.6884601615  1.2e-05
m=64  9.6845578547  3.9e-03  9.6884482212  6.2e-10
```

The polygon error falls by a factor of about 4 in each line. Simpson's error falls much faster, because the speed of the ellipse is smooth and periodic. The function that computes the polygon length follows the algorithm.

```go file=examples/N2/arclength/arclength.go region=polygon
h := (b - a) / float64(m)
p := 0.0
x := gamma(a)
for i := 1; i <= m; i++ {
    y := gamma(a + float64(i)*h)
    p += dist(x, y)
    x = y
}
return p
```

## A curve without a length

A continuous curve need not be rectifiable. Its polygons can grow without bound when the curve wiggles fast.

::: example ex:cur-non-rectifiable (A curve of infinite length)
Let $\boldsymbol{\gamma}(t) = (t, \, t\sin(1/t))$ for $0 < t \le 1$ and $\boldsymbol{\gamma}(0) = (0, 0)$. Since $|t\sin(1/t)| \le t$, the curve is continuous at 0, and it is continuous elsewhere as a composition. Its trace swings between the lines $y = t$ and $y = -t$, as in @fig:cur-non-rectifiable.

Take the times $t_k = 2/((2k + 1)\pi)$, where $\sin(1/t_k) = \pm 1$ with alternating signs. Then the second coordinates of $\boldsymbol{\gamma}(t_k)$ and $\boldsymbol{\gamma}(t_{k+1})$ are $\pm t_k$ and $\mp t_{k+1}$, so the side between them is longer than $t_k$. The partition of the times $0 < t_m < \dots < t_1 < 1$ gives a polygon of length at least
$$ \sum_{k=1}^{m-1} t_k = \frac{2}{\pi} \sum_{k=1}^{m-1} \frac{1}{2k + 1} , $$
which tends to infinity with $m$, like the harmonic series. So $L(\boldsymbol{\gamma}) = \infty$. The curve is differentiable at each $t > 0$, but $\boldsymbol{\gamma}'$ is not bounded near 0, and @thm:arc-length-integral does not apply.
:::

::: figure fig:cur-non-rectifiable {fig=n2-non-rectifiable width=0.8}
The curve $(t, t\sin(1/t))$ for $0 \le t \le 0.4$, between the dashed lines $y = \pm t$. The dots are the points at the times $t_k = 2/((2k + 1)\pi)$, where the curve touches the lines. The polygon through the dots has infinite length, although it stays in a bounded set.
:::

::: check chk:cur-arc-length
1. Find the length of the curve $(e^t\cos t, e^t\sin t)$ for $0 \le t \le 1$.
2. Show that $\ell(\boldsymbol{\gamma}, P) \le L(\boldsymbol{\gamma})$ is an equality for each $P$ if $\boldsymbol{\gamma}$ is a segment, and give a curve where it is strict for $P = \{a, b\}$.
:::
