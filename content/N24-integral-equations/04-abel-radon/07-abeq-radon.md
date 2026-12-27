---
title: Radon's formula
---

Now let $f$ be any smooth function on the plane, and let $x$ be a point. Can we find $f(x)$ from the line integrals of $f$? Johann Radon answered this in 1917 with one more idea: turn $f$ around $x$ and take the mean. The mean is a radial function with the center $x$, and its value at the center is still $f(x)$.

For a continuous function $f$ with compact support let
$$ F_x(q) = \frac{1}{2\pi} \int_0^{2\pi} Rf(\varphi, x \cdot \theta + q) \, d\varphi , \qquad q \ge 0 . $$ {#eq:abeq-tangent-mean}
The line with the parameters $\varphi$ and $x \cdot \theta + q$ is orthogonal to $\theta$ and goes through $x + q\theta$. So it touches the circle with the center $x$ and the radius $q$, and $F_x(q)$ is the mean of the integrals over all lines at the distance $q$ from $x$ (@fig:abeq-tangents).

::: figure fig:abeq-tangents {fig=n24-abeq-tangents width=0.62}
Lines at the same distance $q$ from the point $x$. The number $F_x(q)$ is the mean of the integrals of $f$ over all of them. The shaded region is the set where $f$ is not 0.
:::

::: theorem thm:abeq-radon (Radon's inversion formula) {lean="none: Mathlib has no Radon transform"}
Let $f \in C^2(\mathbb{R}^2)$ have compact support. For every $x \in \mathbb{R}^2$ the function $F_x$ is in $C^1[0, \infty)$, and
$$ f(x) = - \frac1\pi \int_0^\infty \frac{F_x'(q)}{q} \, dq . $$ {#eq:abeq-radon}
The integral converges absolutely.
:::

This is **Radon's inversion formula**. The proof uses only that $f$ is in $C^1$.

::: proof
Let $M(r) = \frac{1}{2\pi} \int_0^{2\pi} f \big( x + r (\cos \psi, \sin \psi) \big) \, d\psi$ be the mean of $f$ over the circle with the center $x$ and the radius $r$. We may differentiate under the integral, since the derivatives of $f$ are continuous with compact support. So $M \in C^1[0, \infty)$, $M(0) = f(x)$, and $M(r) = 0$ for large $r$.

We claim that $F_x$ is the line transform of $M$. The points of the line in @eq:abeq-tangent-mean are $x + q\theta + t\theta^\perp$ with $t \in \mathbb{R}$. We have $q\theta + t\theta^\perp = r \big( \cos(\varphi + \psi), \sin(\varphi + \psi) \big)$ with $r = \sqrt{q^2 + t^2}$ and an angle $\psi$ that depends on $q$ and $t$ but not on $\varphi$. The function $f$ is bounded and has compact support, so Fubini's theorem gives
$$ F_x(q) = \int_{-\infty}^\infty \frac{1}{2\pi} \int_0^{2\pi} f \big( x + r (\cos(\varphi + \psi), \sin(\varphi + \psi)) \big) \, d\varphi \, dt = \int_{-\infty}^\infty M \big( \sqrt{q^2 + t^2} \big) \, dt . $$
In the inner integral we replaced $\varphi + \psi$ by $\varphi$, which is allowed for a function with the period $2\pi$. So $F_x$ is the line transform of $M$. By part 1 of @thm:abeq-radial-inversion it is in $C^1[0, \infty)$, and $\frac{F_x'(q)}{q}$ is integrable. By @eq:abeq-center $M(0) = -\frac1\pi \int_0^\infty \frac{F_x'(q)}{q} \, dq$.
:::

The formula says how to compute. Take the mean over all lines at each distance $q$ from $x$, and add its decrease from $q$ to $q + dq$ with the weight $\frac{1}{\pi q}$. In numbers this is a short sum.

::: algorithm alg:abeq-radon (The value at one point)
Input: `mean[j]`, the mean $F_x(jd)$ for $j = 0, 1, \dots$ with a step $d$. The last entry must be 0. Output: an approximation of $f(x)$. On each step the factor $\frac1q$ is replaced by its value in the middle. This is the function `Radon` of `examples/N24/abel`, and `Tangents` computes the means.

```go file=examples/N24/abel/abel.go region=radon
sum := 0.0
for j := 0; j+1 < len(mean); j++ {
    q := (float64(j) + 0.5) * d
    sum -= (mean[j+1] - mean[j]) / q
}
return sum / math.Pi
```
:::

::: example ex:abeq-radon-point (A point that is not the center)
Let $f(x) = (1 - |x|^2)^3$ for $|x| \le 1$ and 0 outside. This function is in $C^2$, and $Rf(\varphi, p) = \frac{32}{35} (1 - p^2)^{7/2}$ for $|p| \le 1$ by @eq:abeq-radial-powers. We compute $f$ at $x = (\frac12, 0)$, where the exact value is $(\frac34)^3 = 0.421875$. The line with the angle $\varphi$ at the distance $q$ from $x$ has $p = \frac12 \cos \varphi + q$. The means are these.

| $q$ | 0 | 0.25 | 0.5 | 0.75 | 1 | 1.25 | 1.5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $F_x(q)$ | 0.5985 | 0.5468 | 0.4120 | 0.2300 | 0.0754 | 0.0074 | 0 |

With the steps $d = 0.1$, $0.05$ and $0.025$ the program gives $0.420940$, $0.421641$ and $0.421816$. In the last sum the lines with $q < \frac12$ give only $0.2494$ of the value $0.4218$. The rest comes from lines that are farther from $x$.
:::

::: example ex:abeq-interior (The lines near a point are not enough)
Let $0 < \varepsilon < b$. There is a radial function $f$ in $C^1(\mathbb{R}^2)$ with $f(x) = 0$ for $|x| \ge b$, for which the integral over each line at a distance less than $\varepsilon$ from 0 is 0, and still $f(0) \ne 0$.

To find it, we choose the line transform first. Let $F \ge 0$ be a function in $C^2[0, \infty)$ that is positive for $\varepsilon < p < b$ and 0 elsewhere, for example $F(p) = (p - \varepsilon)^3 (b - p)^3$ there. In the variable $t$ of @eq:abeq-outside, $G$ is in $C^2[0, b^2]$, and it is 0 together with $G'$ at 0. By @cor:abeq-smooth-data the function $u = \frac{1}{\sqrt\pi} J^{1/2} G'$ solves Abel's equation with the right side $G$. Since $G'(0) = 0$, we have $G' = J^1 G''$ and $u = \frac{1}{\sqrt\pi} J^1 J^{1/2} G''$, so $u \in C^1[0, b^2]$ and $u(0) = u'(0) = 0$. Let $f(x) = u(b^2 - |x|^2)$ for $|x| \le b$ and $f(x) = 0$ outside. This is a function in $C^1(\mathbb{R}^2)$, and its line transform is $F$. By @eq:abeq-center and integration by parts
$$ f(0) = - \frac1\pi \int_\varepsilon^b \frac{F'(p)}{p} \, dp = - \frac1\pi \int_\varepsilon^b \frac{F(p)}{p^2} \, dp < 0 . $$

In medicine this is the interior problem: rays through a small region of the body do not determine the density in this region. Rays that miss the region are needed too.
:::

::: check chk:abeq-radon
1. Use @eq:abeq-center for $f(x) = e^{-\pi |x|^2}$ and compute $f(0)$ from its line transform. This function has no compact support, but the formula holds for it too.
2. Let $f(x) = 0$ for $|x| \ge b$. For which $q$ is $F_x(q) = 0$ for certain?
3. Let $f$ be the function 1 on the disc $|x| < 1$ and 0 outside, and let $|x| > 1$. Then $f(x) = 0$. Is $F_x'(q)$ of one sign? Why can the integral in @eq:abeq-radon be 0?
:::
