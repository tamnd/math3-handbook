---
title: Residues
---

Let $f$ be holomorphic on a punctured disc $0 < |z - a| < r$. By Laurent's theorem (@thm:laur-laurent) the function has an expansion
$$ f(z) = \sum_{n = -\infty}^{\infty} c_n (z - a)^n , \qquad 0 < |z - a| < r , $$ {#eq:res-laurent}
which converges uniformly on each circle $C(a, \rho)$ with $0 < \rho < r$. Integrate it term by term over such a circle (@prop:cint-uniform-limit). By @prop:cint-circle-powers each term with $n \ne -1$ gives $0$, and the term with $n = -1$ gives $2\pi i \, c_{-1}$. So the integral of $f$ over the circle depends on one coefficient of the series.

## The definition

::: definition def:res-residue (Residue)
Let $f$ be holomorphic on $0 < |z - a| < r$, so that $a$ is an isolated singularity of $f$ or a point where $f$ is holomorphic. The **residue** of $f$ at $a$ is the coefficient $c_{-1}$ of @eq:res-laurent. We write it $\operatorname{Res}(f, a)$. For each $\rho$ with $0 < \rho < r$,
$$ \operatorname{Res}(f, a) = \frac{1}{2\pi i} \oint_{C(a, \rho)} f(z) \, dz . $$ {#eq:res-residue-integral}
:::

::: lean def:res-residue
:::

The residue depends only on the values of $f$ near $a$, and it is linear: $\operatorname{Res}(\alpha f + \beta g, a) = \alpha \operatorname{Res}(f, a) + \beta \operatorname{Res}(g, a)$. If $f$ is holomorphic at $a$, or has a removable singularity there, all the coefficients with $n < 0$ are $0$, and the residue is $0$. The residue of $\frac{1}{z - a}$ at $a$ is $1$, and the residue of $\frac{1}{(z - a)^2}$ is $0$. So a pole of order $2$ can have the residue $0$.

::: example ex:res-essential (A residue at an essential singularity)
The series of the exponential gives $e^{1/z} = \sum_{n \ge 0} \frac{1}{n!} z^{-n}$ for $z \ne 0$. The coefficient of $z^{-1}$ is $1$, so $\operatorname{Res}(e^{1/z}, 0) = 1$. In the same way $z^2 e^{1/z}$ has the coefficient $\frac{1}{3!}$ at $z^{-1}$, from the term $z^2 \cdot \frac{1}{3!} z^{-3}$, and its residue at $0$ is $\frac16$.
:::

At an essential singularity the series is the only general method. At a pole there are rules that need no full series.

## Simple poles

::: proposition prop:res-simple-pole (Residues at simple poles)
1. If $f$ has a pole of order $1$ at $a$, then $\operatorname{Res}(f, a) = \lim_{z \to a} (z - a) f(z)$.
2. Let $g$ and $h$ be holomorphic near $a$, with $h(a) = 0$ and $h'(a) \ne 0$. Then
$$ \operatorname{Res}\Big( \frac{g}{h}, a \Big) = \frac{g(a)}{h'(a)} . $$ {#eq:res-simple-pole}
:::

::: proof
Part 1. The series @eq:res-laurent is $f(z) = \frac{c_{-1}}{z - a} + \sum_{n \ge 0} c_n (z - a)^n$, so $(z - a) f(z) = c_{-1} + \sum_{n \ge 0} c_n (z - a)^{n+1}$. The power series on the right is continuous at $a$, and its value there is $c_{-1}$.

Part 2. The Taylor series of $h$ at $a$ starts with $h'(a)(z - a)$, so $h(z) = (z - a) h_1(z)$ with $h_1$ holomorphic near $a$ and $h_1(a) = h'(a) \ne 0$. Then $(z - a) \frac{g(z)}{h(z)} = \frac{g(z)}{h_1(z)} \to \frac{g(a)}{h'(a)}$. If $g(a) \ne 0$, the pole is simple and part 1 applies. If $g(a) = 0$, the singularity is removable, and both sides are $0$.
:::

::: lean prop:res-simple-pole
:::

::: example ex:res-quartic (The poles of $1/(1 + z^4)$)
The zeros of $1 + z^4$ are the four numbers $a_k = e^{i\pi(2k+1)/4}$, $k = 0, 1, 2, 3$. The derivative $4z^3$ is not $0$ there, and @eq:res-simple-pole gives
$$ \operatorname{Res}\Big( \frac{1}{1 + z^4}, a_k \Big) = \frac{1}{4 a_k^3} = \frac{a_k}{4 a_k^4} = -\frac{a_k}{4} , $$
since $a_k^4 = -1$. At $a_0 = e^{i\pi/4} = \frac{1 + i}{\sqrt2}$ the residue is $-\frac{1 + i}{4\sqrt2}$.
:::

::: example ex:res-cot (The residues of $\pi \cot \pi z$)
Let $g(z) = \pi \cos \pi z$ and $h(z) = \sin \pi z$. The zeros of $h$ are the integers $n$ (@prop:cps-trig-zeros), and $h'(n) = \pi \cos \pi n = \pm \pi \ne 0$. So $\pi \cot \pi z = g/h$ has a simple pole at each integer, with the residue $\frac{\pi \cos \pi n}{\pi \cos \pi n} = 1$. In the same way, $\frac{\pi}{\sin \pi z}$ has the residue $\frac{\pi}{\pi \cos \pi n} = (-1)^n$ at $n$. @sec:res-sums uses both functions.
:::

## Poles of higher order

::: proposition prop:res-higher-pole (Residues at poles of order $m$) {lean="none: needs the iterated derivatives of a removable extension and the limit of these derivatives; the proof is long"}
If $f$ has a pole of order $m$ at $a$, then
$$ \operatorname{Res}(f, a) = \frac{1}{(m - 1)!} \lim_{z \to a} \frac{d^{m-1}}{dz^{m-1}} \big( (z - a)^m f(z) \big) . $$ {#eq:res-higher-pole}
:::

::: proof
The series @eq:res-laurent starts with the term $n = -m$. So $g(z) = (z - a)^m f(z) = \sum_{n \ge -m} c_n (z - a)^{n+m}$ is a power series near $a$. The coefficient $c_{-1}$ is its coefficient of $(z - a)^{m-1}$, which is $g^{(m-1)}(a)/(m - 1)!$ by the formula for Taylor coefficients of Chapter 4. The derivative $g^{(m-1)}$ is continuous at $a$, so its value there is the limit.
:::

For $f(z) = \frac{1}{(z^2 + 1)^2}$ the point $i$ is a pole of order $2$. Here $g(z) = (z - i)^2 f(z) = (z + i)^{-2}$ and $g'(z) = -2(z + i)^{-3}$. So $\operatorname{Res}(f, i) = -2 (2i)^{-3} = \frac{-2}{-8i} = -\frac{i}{4}$.

The formula needs $m - 1$ derivatives, and a short series is often faster. We need the series of $\cot$ near $0$. With $\sin w = w (1 - \frac{w^2}{6} + \frac{w^4}{120} - \dots)$ and $\cos w = 1 - \frac{w^2}{2} + \frac{w^4}{24} - \dots$, division of the series gives
$$ \pi \cot \pi z = \frac{1}{z} - \frac{\pi^2}{3} z - \frac{\pi^4}{45} z^3 - \dots , \qquad 0 < |z| < 1 . $$ {#eq:res-cot-series}
Chapter 5 writes all the coefficients with Bernoulli numbers (@prop:laur-bernoulli). From @eq:res-cot-series, the function $\frac{\pi \cot \pi z}{z^2}$ has a pole of order $3$ at $0$, and its residue is the coefficient of $z$ in $\pi \cot \pi z$, which is $-\frac{\pi^2}{3}$. @eq:res-higher-pole would need two derivatives of $\pi z \cot \pi z$.

## The residue at infinity

A function that is holomorphic on $|z| > R$ has a Laurent series $f(z) = \sum_{n \in \mathbb{Z}} c_n z^n$ there, and its integral over a circle $C(0, \rho)$ with $\rho > R$ is $2\pi i \, c_{-1}$, as above. The circle runs counterclockwise about $0$, and so it runs clockwise about the point $\infty$ of the extended plane. This explains the sign in the next definition.

::: definition def:res-residue-infinity (Residue at infinity)
Let $f$ be holomorphic on $|z| > R$. The residue of $f$ at $\infty$ is
$$ \operatorname{Res}(f, \infty) = -\frac{1}{2\pi i} \oint_{C(0, \rho)} f(z) \, dz = -c_{-1} , \qquad \rho > R . $$ {#eq:res-residue-infinity}
:::

::: lean def:res-residue-infinity
:::

The substitution $z = 1/w$ maps $C(0, \rho)$ to $C(0, 1/\rho)$ run clockwise, and $dz = -dw/w^2$. Hence $\operatorname{Res}(f, \infty) = -\operatorname{Res}\big( f(1/w)/w^2, 0 \big)$. For example, $\operatorname{Res}(\frac1z, \infty) = -1$, although $\frac1z$ is holomorphic at $\infty$ in the sense of Chapter 5 (@def:laur-infinity). A rational function $P/Q$ with $\deg Q \ge \deg P + 2$ has $|f(z)| \le K/|z|^2$ for large $|z|$, so $c_{-1} = 0$ and its residue at $\infty$ is $0$.

::: check chk:res-residues
1. Find the residues of $\frac{z}{z^2 - 1}$ at $1$ and at $-1$.
2. Find the residue of $\frac{e^z}{z^2}$ at $0$.
3. Find the residue of $z^3 e^{1/z}$ at $0$ and the residue of $\frac{z^2 + 1}{z^3}$ at $\infty$.
:::
