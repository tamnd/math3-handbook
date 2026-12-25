---
title: Damping and the two halves of the energy
---

## Damped waves

Real strings stop. The simplest model adds a friction that is proportional to the speed,
$$ u_{tt} + a \, u_t = \Delta u \ \text{ in } U \times [0, \infty) , \qquad u = 0 \ \text{ on } \partial U \times [0, \infty) , $$ {#eq:pne-damped}
with a constant $a > 0$. As in @eq:pne-wave-energy one gets $E' = -a \int_U u_t^2 \, dx \le 0$. But how fast does $E$ fall? At a moment with $u_t = 0$ it does not fall at all. The remedy is to change the energy a little.

::: proposition prop:pne-damped (Exponential decay) {lean="none: needs the energy identity for the damped wave equation on a bounded domain, which Mathlib does not have"}
Let $U$ be bounded with a smooth boundary, let $\lambda_1$ be its first Dirichlet eigenvalue, and let $u$ be a solution of @eq:pne-damped of class $C^2$ on $\bar U \times [0, \infty)$. Let $0 < \beta \le \frac a2$ and $\gamma = \beta (a - \beta) < \lambda_1$. Then
$$ E(t) \le \frac{6 \lambda_1}{\lambda_1 - \gamma} \, e^{-2\beta t} \, E(0) \qquad (t \ge 0) . $$ {#eq:pne-damped-decay}
:::

@exr:pne-damped asks for the proof. The changed energy is $F = \frac12 \int_U \big( (u_t + \beta u)^2 + |\nabla u|^2 - \gamma u^2 \big) \, dx$. It satisfies $F' \le -2\beta F$, and by Poincaré's inequality it is comparable with $E$.

Which rates does this give? If $a < 2\sqrt{\lambda_1}$, then $\beta = \frac a2$ is allowed, since $\gamma = \frac{a^2}{4}$. The rate is $a$. If $a \ge 2\sqrt{\lambda_1}$, each $\beta$ below
$$ \beta^* = \frac{a - \sqrt{a^2 - 4\lambda_1}}{2} $$ {#eq:pne-best-rate}
is allowed, because $\beta^* (a - \beta^*) = \lambda_1$. So all rates below $2\beta^*$ are possible. The first mode shows that these rates are best. Let $\varphi_1$ be the first eigenfunction, and assume that it is of class $C^2$ on $\bar U$, as on an interval. Then $e^{-\beta t} \varphi_1$ solves @eq:pne-damped if $\beta^2 - a\beta + \lambda_1 = 0$. For $a < 2\sqrt{\lambda_1}$ the roots have the real part $\frac a2$, and the energy falls like $e^{-at}$ up to a bounded factor. For $a > 2\sqrt{\lambda_1}$ the smaller root is $\beta^*$. For $a = 2\sqrt{\lambda_1}$ the root is double, and $(1 + \frac a2 t) \, e^{-at/2} \varphi_1$ is a solution too. Its energy is of the size $t^2 e^{-at}$. So here the rate $a$ itself is false, and each smaller rate is true.

So $a = 2\sqrt{\lambda_1}$ is best. With more friction the string creeps back to rest.

::: example ex:pne-damped-string (The best damping of a string)
Let $U = (0, 1)$, so $\lambda_1 = \pi^2$. The best damping is $a = 2\pi$, the *critical damping* of the first mode. Then for large $t$ the energy falls in each unit of time by a factor close to $e^{-2\pi} = 0.0019$. When the first mode starts from rest, the first unit of time gives only the factor $0.050$, because of the term $\frac a2 t$. With $a = 1$ the rate is $1$. With $a = 20$ it is $20 - \sqrt{400 - 4\pi^2} = 1.013$, hardly more. @fig:pne-damped shows the rate for all $a$.
:::

::: figure fig:pne-damped {fig=n9-pne-damped width=0.75}
The decay rate of the energy of a damped string of length $1$ against the damping $a$: the rate $a$ for $a \le 2\pi$ and $a - \sqrt{a^2 - 4\pi^2}$ for $a \ge 2\pi$. The largest value is $2\pi$ at $a = 2\pi$. The thin curve is the rate of the second mode, with $4\pi^2$ in place of $\pi^2$. It is never below the first one.
:::

## Kinetic and potential energy

Now let $a = 0$. What does each half of the energy do?

::: example ex:pne-plucked (The plucked string)
In @ex:pwv-plucked the string of length $1$ is pulled to the height $1$ at $x = \frac14$, and $c = 1$. Its sine coefficients are $b_k = \frac{32 \sin(k\pi/4)}{3 k^2 \pi^2}$. Put the series of $g$ into the formula of that example. Then $u = \sum_k b_k \cos k\pi t \, \sin k\pi x$, as in @prop:psv-string, although $g$ has a corner here. The mode $k$ has the energy $\frac14 k^2 \pi^2 b_k^2$ at all times, with the kinetic part $\frac14 k^2 \pi^2 b_k^2 \sin^2 k\pi t$. The total is
$$ E = \sum_{k=1}^\infty \frac{k^2 \pi^2 b_k^2}{4} = \frac{256}{9\pi^2} \sum_{k=1}^\infty \frac{\sin^2 (k\pi/4)}{k^2} = \frac{256}{9\pi^2} \cdot \frac{3\pi^2}{32} = \frac83 . $$
This is $\frac12 \int_0^1 g'^2 \, dx = \frac12 \big( 16 \cdot \frac14 + \frac{16}{9} \cdot \frac34 \big)$. At the start all of it is potential. For $0 < t < \frac14$ only the piece between the two corners moves. It has the length $2t$ and the speed $\frac83$ downward, so the kinetic energy is $\frac{64}{9} t$. It grows to $\frac{16}{9}$ at $t = \frac14$, stays there until $t = \frac34$, and falls to $0$ at $t = 1$. Then all repeats. @fig:pne-string shows this. The halves are equal only at single moments, but their means over $0 \le t \le 1$ are both $\frac43$.
:::

::: figure fig:pne-string {fig=n9-pne-string width=0.8}
Kinetic and potential energy of the plucked string of @ex:pne-plucked, computed with $4000$ terms of the series, and their sum $\frac83$.
:::

On the whole line the wave runs away, and then the balance is exact.

::: proposition prop:pne-equipartition (Equal halves) {lean="none: needs the Fourier transform solution of the wave equation in R^n with the Riemann-Lebesgue lemma for the energies, a long computation not done here"}
Let $g \in C^2(\mathbb{R})$ and $h \in C^1(\mathbb{R})$ be $0$ for $|x| \ge R$, and let $u$ solve $u_{tt} = u_{xx}$ with these data. Then for all $t \ge R$
$$ \frac12 \int_{\mathbb{R}} u_t^2 \, dx = \frac12 \int_{\mathbb{R}} u_x^2 \, dx = \frac E2 . $$ {#eq:pne-equipartition}
:::

This is **equipartition of energy**: each half gets the same. The reason is d'Alembert's formula: $u$ is a wave to the left plus a wave to the right. For one of them $u_t = \pm u_x$, so its halves are equal. At the time $R$ the two have separated (@exr:pne-equipartition).

::: check chk:pne-damping
1. For which $a$ is the damping of a square membrane with the side $1$ best, and what is the best rate?
2. Let $U = (0, 1)$ and $a = 3$. Find $\beta$ and $\omega > 0$ for which $e^{-\beta t} \cos(\omega t) \sin \pi x$ solves @eq:pne-damped. Which rate does @prop:pne-damped give?
3. Let $g = 0$ and let $h \ne 0$ satisfy $h = 0$ for $|x| \ge R$. What are the two halves at $t = 0$ and at $t = R$?
:::
