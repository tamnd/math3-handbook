---
title: The integral formula
---

Cauchy's theorem of Chapter 3 says that the integral of a holomorphic function around a closed curve in a disc is $0$. The same theorem, applied to a quotient, gives much more: the values of the function inside a circle are fixed by its values on the circle. All the results of this chapter come from that formula.

## The formula on a disc

The first step is a fact about open sets. If $U$ is open and the closed disc $\bar D(a, r)$ lies in $U$, then a slightly larger open disc $D(a, R)$ with $R > r$ also lies in $U$. The closed disc is compact, the complement of $U$ is closed, and the distance between a compact set and a disjoint closed set is positive (@cor:mcont-nearest-point). If that distance is $\delta$, any $R < r + \delta$ works.

::: theorem thm:cif-integral-formula (Cauchy's integral formula)
Let $U$ be open, let $f$ be holomorphic on $U$, and let $\bar D(a, r) \subseteq U$. Then for each $z$ with $|z - a| < r$,
$$ f(z) = \frac{1}{2\pi i} \oint_{C(a, r)} \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$ {#eq:cif-formula}
:::

::: proof
Choose $R > r$ with $D(a, R) \subseteq U$, and fix $z$ with $|z - a| < r$. Define $g$ on $D(a, R)$ by
$$ g(\zeta) = \frac{f(\zeta) - f(z)}{\zeta - z} \quad (\zeta \neq z), \qquad g(z) = f'(z) . $$
The function $g$ is holomorphic on $D(a, R) \setminus \{z\}$ by @prop:hol-rules, and it is continuous at $z$ because $f$ is complex differentiable there. By @thm:cint-cauchy-disc, applied with the one exceptional point $p = z$, the integral of $g$ along $C(a, r)$ is $0$. So
$$ \oint_{C(a, r)} \frac{f(\zeta)}{\zeta - z} \, d\zeta = f(z) \oint_{C(a, r)} \frac{d\zeta}{\zeta - z} = 2\pi i \, n\big(C(a, r), z\big) f(z) . $$
The index $n(C(a, r), z)$ is constant on the disc $D(a, r)$, which is connected and misses the circle (@thm:cint-index-integer). At the centre it is $1$ by @prop:cint-circle-powers. So it is $1$ at $z$, and the formula follows.
:::

::: lean thm:cif-integral-formula
:::

The formula @eq:cif-formula is **Cauchy's integral formula**. It is a statement with no analogue for real functions. A differentiable function on an interval is not fixed by its values at the two ends, but a holomorphic function on a disc is fixed by its values on the boundary circle. The weights that the formula gives to the values on the circle are the moduli $1/|\zeta - z|$ of @fig:cif-opening.

For a point $z$ outside the closed disc the same integral is $0$. Then $\zeta \mapsto f(\zeta)/(\zeta - z)$ is holomorphic on the disc $D(a, R')$ with $R' = \min(R, |z - a|) > r$, and @thm:cint-cauchy-disc applies. On the circle itself the integral does not exist in general.

::: example ex:cif-integrals (Integrals by the formula)
The formula turns integrals into values. For the circle $|\zeta| = 2$ and the point $1$,
$$ \oint_{|\zeta| = 2} \frac{e^\zeta}{\zeta - 1} \, d\zeta = 2\pi i \, e . $$
For $\oint_{|\zeta| = 2} \frac{d\zeta}{\zeta^2 + 1}$ write $\frac{1}{\zeta^2 + 1} = \frac{1}{2i} \big( \frac{1}{\zeta - i} - \frac{1}{\zeta + i} \big)$. The formula with $f = 1$ gives $2\pi i$ for each term, so the integral is $0$. For the circle $|\zeta| = 1$, the factor $\frac{1}{\zeta + i}$ is not a problem but $\frac{1}{\zeta - i}$ has its pole on the circle, and the integral does not exist.
:::

::: pitfall
The formula needs the closed disc inside $U$, not only the open disc. The function $f(z) = 1/(1 - z)$ is holomorphic on $\mathbb{D}$, but on the circle $C(0, 1)$ it is not even defined at $1$. Take a circle $C(0, r)$ with $r < 1$ and let $r$ grow only after the formula has been applied.
:::

## The mean value

At the centre, $z = a$, the parametrization $\zeta = a + re^{it}$ gives $d\zeta = i r e^{it} \, dt = i(\zeta - a) \, dt$. The factor $\zeta - a$ cancels, and the formula becomes an average.

::: proposition prop:cif-mean-value (Mean value property)
Let $f$ be holomorphic on an open set that contains $\bar D(a, r)$. Then
$$ f(a) = \frac{1}{2\pi} \int_0^{2\pi} f(a + re^{it}) \, dt . $$ {#eq:cif-mean-value}
The same holds for the real part $u$ and the imaginary part $v$ of $f$.
:::

::: proof
Put $z = a$ in @eq:cif-formula and use $d\zeta = i(\zeta - a) \, dt$. The real and imaginary parts of an integral are the integrals of the real and imaginary parts.
:::

::: lean prop:cif-mean-value
:::

So the value at the centre of a circle is the mean of the values on the circle. @fig:cif-mean-value shows twelve values of $e^z$ on the unit circle. Their mean is a trapezoid sum for @eq:cif-mean-value, and it agrees with $e^0 = 1$ to eight digits. @sec:cif-computing explains why so few points give so many digits.

::: figure fig:cif-mean-value {fig=n5-cif-mean-value width=1}
(a) Twelve equally spaced points $z_k = e^{2\pi i k/12}$ on the unit circle. (b) The image of the circle under $e^z$ and the twelve values $e^{z_k}$. Their mean is $1 + 1/12! + 1/24! + \dots$, which differs from $e^0 = 1$ by about $2 \cdot 10^{-9}$.
:::

For the real part, @eq:cif-mean-value says that $u(a)$ is the mean of $u$ on each circle about $a$ inside the domain. Chapter 8 studies this property for all harmonic functions. Here it has a first consequence. A real part cannot have a strict maximum at a point of $U$, since then the mean on a small circle would be smaller than the value at the centre.

::: check chk:cif-formula
1. Compute $\oint_{|\zeta| = 3} \frac{\cos \zeta}{\zeta - \pi} \, d\zeta$ and $\oint_{|\zeta| = 3} \frac{\zeta^2}{\zeta - 4} \, d\zeta$.
2. Let $f$ be entire with $f(e^{it}) = e^{2it}$ for all $t$. Find $f(0)$ and $f(1/2)$.
3. Show that $\frac{1}{2\pi} \int_0^{2\pi} \cos(\cos t) \cosh(\sin t) \, dt = 1$. Use $f(z) = \cos z$.
:::
