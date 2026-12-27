---
title: Functions of the distance
---

Look at a glowing gas in a long tube from the side. Each line of sight adds the light of all points that it meets. If the gas is brighter near the axis, how can we find the light of a single point from these sums?

In a section of the tube we have a function $f$ on the plane and its integrals over lines. For an angle $\varphi$ let $\theta = (\cos \varphi, \sin \varphi)$ and $\theta^\perp = (-\sin \varphi, \cos \varphi)$. The line with the points $p\theta + t\theta^\perp$, $t \in \mathbb{R}$, is orthogonal to $\theta$ and has the distance $|p|$ from 0. We write
$$ Rf(\varphi, p) = \int_{-\infty}^\infty f(p\theta + t\theta^\perp) \, dt $$ {#eq:abeq-line-integral}
whenever the integral converges absolutely. This is the Radon transform of $f$. C6, Section 8.8 treats it for the reconstruction of pictures, with the same angle and with the letter $s$ for our $p$. We need nothing from there. The pairs $(\varphi, p)$ and $(\varphi + \pi, -p)$ belong to the same line, so
$$ Rf(\varphi + \pi, -p) = Rf(\varphi, p) . $$ {#eq:abeq-even}

This section takes the case of the tube, where $f$ depends only on the distance from the axis (@fig:abeq-radial). Then $Rf$ does not depend on $\varphi$. On the line at the distance $p \ge 0$ the point $t$ has the distance $r = \sqrt{p^2 + t^2}$ from 0. For $t > 0$ we have $dt = \frac{r \, dr}{\sqrt{r^2 - p^2}}$, and the two halves of the line give the same.

::: definition def:abeq-radial-transform (Line transform of a radial function) {lean="none: Mathlib has no Radon transform"}
Let $f$ be a Borel function on $[0, \infty)$. The **line transform of a radial function** $f(|x|)$ is
$$ F(p) = 2 \int_p^\infty \frac{f(r) \, r}{\sqrt{r^2 - p^2}} \, dr = 2 \int_0^\infty f \big( \sqrt{p^2 + t^2} \big) \, dt , \qquad p \ge 0 , $$ {#eq:abeq-radial-transform}
for all $p$ for which the integral converges absolutely.
:::

::: figure fig:abeq-radial {fig=n24-abeq-radial width=0.9}
(a) A radial function and a line at the distance $p$ from its center. Darker means a larger value. (b) The function $f(r) = (1 - r^2)^2 (1 + 4r^2)$ of the picture. (c) Its line transform $F(p)$. The dot belongs to the line in (a), which has $p = 0.45$.
:::

The kernel is that of Abel, if we count from the outside. If $f(r) = 0$ for $r \ge b$, put
$$ s = b^2 - r^2 , \quad t = b^2 - p^2 , \quad u(s) = f \big( \sqrt{b^2 - s} \big) , \quad G(t) = F \big( \sqrt{b^2 - t} \big) . $$ {#eq:abeq-outside}
Then $r \, dr = -\frac12 ds$ and $r^2 - p^2 = t - s$, and @eq:abeq-radial-transform becomes $G(t) = \int_0^t \frac{u(s)}{\sqrt{t - s}} \, ds$ for $0 \le t \le b^2$.

::: theorem thm:abeq-radial-inversion (Inversion for radial functions) {lean="none: Mathlib has no Abel equation"}
Let $f \in C^1[0, \infty)$ with $f(r) = 0$ for $r \ge b$, and let $F$ be its line transform.

1. $F \in C^1[0, \infty)$, and for $p > 0$
$$ F'(p) = 2p \int_p^\infty \frac{f'(r)}{\sqrt{r^2 - p^2}} \, dr . $$ {#eq:abeq-radial-derivative}
Also $|F'(p)| \le 2 M p \operatorname{arcosh} \frac bp$ for $0 < p \le b$, with $M = \max |f'|$, and $F'(0) = 0$.
2. For every $r \ge 0$
$$ f(r) = - \frac1\pi \int_r^\infty \frac{F'(p)}{\sqrt{p^2 - r^2}} \, dp . $$ {#eq:abeq-radial-inversion}
For $r = 0$ this is
$$ f(0) = - \frac1\pi \int_0^\infty \frac{F'(p)}{p} \, dp . $$ {#eq:abeq-center}
:::

::: proof
*Part 1.* In the second form of @eq:abeq-radial-transform the integrand is 0 for $t > b$. Its derivative in $p$ is $f'(\sqrt{p^2 + t^2}) \, \frac{p}{\sqrt{p^2 + t^2}}$, and this has size at most $M$. So $F$ is continuous on $[0, \infty)$, and for $p > 0$ we may differentiate under the integral (@thm:mct-parameter-derivative):
$$ F'(p) = 2p \int_0^\infty \frac{f' \big( \sqrt{p^2 + t^2} \big)}{\sqrt{p^2 + t^2}} \, dt . $$
This is continuous in $p > 0$ by dominated convergence, and the substitution $r = \sqrt{p^2 + t^2}$ gives @eq:abeq-radial-derivative. The bound follows from $\int_p^b \frac{dr}{\sqrt{r^2 - p^2}} = \operatorname{arcosh} \frac bp$. This number grows only like $\log \frac{2b}{p}$ as $p \to 0$, so $F'(p) \to 0$. By the mean value theorem $F'(0)$ exists and is 0, and $F'$ is continuous at 0.

*Part 2.* We use the functions of @eq:abeq-outside. For $0 \le t < b^2$ the chain rule gives $G'(t) = - \frac{F'(p)}{2p}$ with $p = \sqrt{b^2 - t}$. By part 1, $\int_0^{b^2} |G'(t)| \, dt = \int_0^b |F'(p)| \, dp < \infty$. Also $G(0) = F(b) = 0$, and $G$ is continuous on $[0, b^2]$. So $G$ is absolutely continuous. By @cor:abeq-smooth-data with $\alpha = \frac12$
$$ u(t) = \frac1\pi \int_0^t \frac{G'(s)}{\sqrt{t - s}} \, ds \qquad \text{for almost every } t \in (0, b^2) . $$
Substitute $s = b^2 - p^2$ and $t = b^2 - r^2$. Then $G'(s) \, ds = F'(p) \, dp$, and $p$ runs from $b$ down to $r$. This is @eq:abeq-radial-inversion for almost every $r \in (0, b)$. For $r \ge b$ both sides are 0.

The left side is continuous in $r$. For the right side put $p = \sqrt{r^2 + q^2}$, so that $\frac{dp}{\sqrt{p^2 - r^2}} = \frac{dq}{p}$. The right side is $-\frac1\pi \int_0^\infty \frac{F'(p)}{p} \, dq$ with $p = \sqrt{r^2 + q^2}$. For $q < b$ the integrand has size at most $2M \operatorname{arcosh} \frac bq$, and for $q \ge b$ it is 0. This bound is integrable and does not depend on $r$. The integrand is a continuous function of $r \ge 0$ for each $q > 0$. So the right side is continuous for $r \ge 0$ (@thm:mct-parameter-continuity), and the two sides are equal for every $r$, also for $r = 0$.
:::

::: pitfall pit:abeq-far-lines (The center needs all lines)
A line at the distance $p$ does not meet the points with $|x| < p$. Still, by @eq:abeq-radial-inversion the value $f(r)$ depends on all $F(p)$ with $p \ge r$. The lines through the center are not enough for $f(0)$, because they also carry the sum of everything outside. The other lines tell how much to subtract.
:::

The disc has $f = 1$ for $r < 1$ and $f = 0$ for $r > 1$, so $f$ is not in $C^1$. But the proof gives a result for it too. Let $f$ be a Borel function with $\int_0^b |f(r)| \, r \, dr < \infty$ and $f(r) = 0$ for $r \ge b$. Let $F$ be absolutely continuous on $[a, b]$ for each $a > 0$, with $F(b) = 0$. Then @eq:abeq-radial-inversion holds for almost every $r > 0$. Indeed, $u$ is in $L^1$ and solves Abel's equation, and $G$ is absolutely continuous on each interval $[0, b^2 - a^2]$ with $G(0) = 0$. So @cor:abeq-smooth-data applies there.

::: example ex:abeq-radial-table (Four functions)
*The disc.* The line at the distance $p < 1$ has a chord of the length $F(p) = 2\sqrt{1 - p^2}$ in it. As a check of the inversion, put $w = p^2$:
$$ - \frac1\pi \int_r^1 \frac{F'(p) \, dp}{\sqrt{p^2 - r^2}} = \frac1\pi \int_r^1 \frac{2p \, dp}{\sqrt{(1 - p^2)(p^2 - r^2)}} = \frac1\pi \int_{r^2}^1 \frac{dw}{\sqrt{(1 - w)(w - r^2)}} = 1 . $$

*Powers.* Let $f(r) = (1 - r^2)^m$ for $r \le 1$ and 0 outside, with an integer $m \ge 0$. With $c = \sqrt{1 - p^2}$ we get
$$ F(p) = \int_{-c}^c (c^2 - t^2)^m \, dt = B \big( \tfrac12, m + 1 \big) \, (1 - p^2)^{m + \frac12} . $$ {#eq:abeq-radial-powers}
For $m = 1, 2, 3$ the factor is $\frac43, \frac{16}{15}, \frac{32}{35}$. So the function $1 - r^2$ has $F(p) = \frac43 (1 - p^2)^{3/2}$.

*The Gaussian function.* For $f(r) = e^{-\pi r^2}$ we have $F(p) = e^{-\pi p^2} \int e^{-\pi t^2} \, dt = e^{-\pi p^2}$. It is its own line transform. It has no compact support, but @eq:abeq-radial-inversion holds for it by @exr:abeq-decay.

*A column of gas.* The function of @fig:abeq-radial is $f = (1 - r^2)^2 (1 + 4r^2) = 5(1 - r^2)^2 - 4(1 - r^2)^3$. Its largest value, about $1.157$, is not at the center but at $r = \frac{1}{\sqrt6}$. By @eq:abeq-radial-powers $F(p) = \frac{16}{3} (1 - p^2)^{5/2} - \frac{128}{35} (1 - p^2)^{7/2}$.

| $p$ | 0 | 0.25 | 0.5 | 0.75 |
| --- | --- | --- | --- | --- |
| disc | 2 | 1.9365 | 1.7321 | 1.3229 |
| $1 - r^2$ | 1.3333 | 1.2103 | 0.8660 | 0.3858 |
| $e^{-\pi r^2}$ | 1 | 0.8217 | 0.4559 | 0.1708 |
| column of gas | 1.6762 | 1.6209 | 1.2619 | 0.4727 |

The dip of the last function at its center cannot be seen in $F$, which decreases from 0 to 1.
:::

## A program, and data with errors

Suppose that we know $F$ at the distances $p_i = ih$ for $i = 0, \dots, n - 1$, with $h = \frac bn$. We take $f$ constant on each ring $jh \le r < (j + 1)h$. The line at the distance $p_i$ does not meet the rings with $j < i$. So the outer ring follows from the last line, the next ring from the line before it, and so on to the center. People who use the method call it peeling an onion [@cormack1979].

::: algorithm alg:abeq-rings (A radial function from the outside to the center)
Input: `F[i]`, the line integrals at the distances $\frac{ib}{n}$ for $i = 0, \dots, n - 1$, and the radius $b$ outside of which $f$ is 0. The program calls this radius `R`. Output: `f[j]`, the value on the ring between $\frac{jb}{n}$ and $\frac{(j + 1)b}{n}$. The line $i$ has a chord of the length $2h\sqrt{j^2 - i^2}$ in the disc with the radius $jh$. This is the function `Rings` of `examples/N24/abel`.

```go file=examples/N24/abel/abel.go region=rings
n := len(F)
h := R / float64(n)
chord := func(i, j int) float64 { // the part of the line i inside the radius jh
    return 2 * h * math.Sqrt(float64(j*j-i*i))
}
f := make([]float64, n)
for i := n - 1; i >= 0; i-- { // from the outer ring to the center
    rest := F[i]
    for j := i + 1; j < n; j++ {
        rest -= f[j] * (chord(i, j+1) - chord(i, j))
    }
    f[i] = rest / chord(i, i+1)
}
return f
```
:::

::: example ex:abeq-plasma (A column of gas from the side)
Physicists find the light of a plasma column in this way [@bockasten1961]. We take the column of @ex:abeq-radial-table and compute $F$ at $n$ distances. In a second run we add an error to each value. The errors are pseudo-random numbers between $-0.01 \, F(0)$ and $0.01 \, F(0)$. They come from the rule $z \leftarrow 48271 z \bmod (2^{31} - 1)$ with the start $z = 1$, and the number $z$ gives the error $\big( \frac{2z}{2^{31} - 1} - 1 \big) \cdot 0.01 \, F(0)$. The table shows the root of the mean square of the error in the $n$ values of $f$, each compared with $f$ at the middle of its ring.

| $n$ | 10 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- |
| exact data | 0.0242 | 0.0092 | 0.0034 | 0.0012 | 0.0004 | 0.0002 |
| data with errors | 0.0355 | 0.0430 | 0.0619 | 0.0909 | 0.1346 | 0.1994 |

With exact data more lines are better. With errors, more lines are worse: four times as many lines give about twice the error. This is the factor $n^{1/2}$ of @sec:abeq-loss. @fig:abeq-noise shows the case $n = 80$, where the largest error is $0.43$. The best number of lines in the table is the smallest one. The program divides by the chord $2h\sqrt{2i + 1}$ of the line $i$ in its own ring, and this chord is longer for rings with a large radius. It is shortest near the center, so the largest errors are there. @sec:hske-tikhonov looks for the best compromise in general.
:::

::: figure fig:abeq-noise {fig=n24-abeq-noise width=0.9}
The column of gas from 80 lines. The curve is $f$, and the dots are the values of @alg:abeq-rings. (a) Exact data. (b) Data with errors of at most 1 percent of $F(0)$.
:::

::: check chk:abeq-radial
1. Let $f(r) = r^2$ for $r \le 1$ and 0 outside. Compute $F(p)$ from the table of examples, without an integral.
2. Let $f_a(r) = f(\frac ra)$ with $a > 0$. What is the line transform of $f_a$?
3. For which $p$ must you know $F(p)$, if you want $f(r)$ only for $r \ge \frac12$?
:::
