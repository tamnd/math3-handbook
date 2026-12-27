---
title: Power series and estimates
---

@thm:hsev-equivalent finds a power series near each point. Now we ask how far the series reaches and how large its coefficients are.

::: theorem thm:hsev-taylor (Taylor series on a polydisc) {lean="none: not in Mathlib for several complex variables"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $f \in \mathcal{O}(\Omega)$, and $P(a, r) \subseteq \Omega$. Then
$$ f(z) = \sum_\nu c_\nu (z - a)^\nu \quad \text{for all } z \in P(a, r) , \qquad c_\nu = \frac{\partial^\nu f(a)}{\nu!} , $$ {#eq:hsev-taylor}
where $\partial^\nu = \partial_1^{\nu_1} \cdots \partial_n^{\nu_n}$. The series converges normally on each compact set $K \subset P(a, r)$: the sum of the numbers $\sup_K \lvert c_\nu (z - a)^\nu \rvert$ is finite. For all radii $s < r$ the coefficient $c_\nu$ is the integral @eq:hsev-coefficient over the torus $\mathbb{T}(a, s)$.
:::

::: proof
Let $s < r$. Then $\overline{P}(a, s) \subset \Omega$. The step from 2 to 3 in the proof of @thm:hsev-equivalent gives $f(z) = \sum_\nu c_\nu (z - a)^\nu$ on $P(a, s)$, with the coefficients @eq:hsev-coefficient over $\mathbb{T}(a, s)$.

Apply @lem:hsev-termwise again and again. The series of $\partial^\nu f$ on $P(a, s)$ comes from the series of $f$ term by term. At $z = a$ only the term $c_\nu (z - a)^\nu$ is left, and $\partial^\nu (z - a)^\nu = \nu!$. So $c_\nu = \partial^\nu f(a) / \nu!$. The right side does not contain $s$, so all radii $s < r$ give the same coefficients. Each $z \in P(a, r)$ lies in some $P(a, s)$, and @eq:hsev-taylor holds in all of $P(a, r)$.

Let $K \subset P(a, r)$ be compact. The maximum of $\lvert z_j - a_j \rvert$ on $K$ is smaller than $r_j$, so $K \subset \overline{P}(a, s)$ for some $s < r$. The series converges absolutely at $a + s$, and $\sup_K \lvert c_\nu (z - a)^\nu \rvert \le \lvert c_\nu \rvert s^\nu$.
:::

So the series converges at least in every polydisc with center $a$ that fits into $\Omega$. It can converge in more points, as the next example shows.

::: example ex:hsev-series (A series and all its points)
For $f(z, w) = \frac{1}{3 - z - w}$ and $\lvert z \rvert + \lvert w \rvert < 3$ the geometric series and the binomial formula give
$$ f(z, w) = \sum_{m=0}^\infty \frac{(z + w)^m}{3^{m+1}} = \sum_{j, k \ge 0} \binom{j+k}{j} \frac{z^j w^k}{3^{j+k+1}} . $$ {#eq:hsev-binomial}
The sum of the absolute values of the terms with $j + k = m$ is $(\lvert z \rvert + \lvert w \rvert)^m / 3^{m+1}$. So the series converges absolutely exactly if $\lvert z \rvert + \lvert w \rvert < 3$. In the plane of $\lvert z \rvert$ and $\lvert w \rvert$ this is a triangle, not a rectangle. It is the union of all bidiscs $P(0, (r, 3 - r))$ with $0 < r < 3$. Chapter 2 studies such domains.

The coefficient of $zw$ is $c_{(1,1)} = \frac{2}{27}$. The program of Section 1.3 finds it from $f$ on the unit torus: divide by $\zeta^{\nu + 1}$ and not by $\zeta - z$. With $N = 32$ the error is less than $10^{-13}$.
:::

## Cauchy's estimates

::: proposition prop:hsev-estimates (Cauchy's estimates) {lean="none: not in Mathlib for several complex variables"}
Let $f$ be holomorphic on $P(a, r) \subset \mathbb{C}^n$ with $\lvert f \rvert \le M$. Then for each $\nu$
$$ \lvert \partial^\nu f(a) \rvert \le \nu! \, \frac{M}{r^\nu} . $$ {#eq:hsev-estimate}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $f \in \mathcal{O}(\Omega)$, $K \subset \Omega$ compact and $\delta > 0$. Suppose that the set $K_\delta$ of all $z$ with $\lvert z - w \rvert_\infty \le \delta$ for some $w \in K$ lies in $\Omega$. Then
$$ \sup_K \lvert \partial^\nu f \rvert \le \nu! \, \delta^{-\lvert \nu \rvert} \sup_{K_\delta} \lvert f \rvert . $$ {#eq:hsev-compact-estimate}
:::

::: proof
Let $s < r$. In @eq:hsev-coefficient over $\mathbb{T}(a, s)$ the integrand has at most the size $M / s^{\nu + 1}$, and the torus contributes the factor $(2\pi)^n s_1 \cdots s_n$. So $\lvert c_\nu \rvert \le M / s^\nu$. Let $s \to r$ and use $c_\nu = \partial^\nu f(a) / \nu!$.

For the second part let $w \in K$. The polydisc with center $w$ and all radii $\delta$ lies in $K_\delta$. Apply @eq:hsev-estimate there.
:::

::: corollary cor:hsev-liouville (Liouville's theorem) {lean="none: Mathlib has it as Differentiable.exists_const_forall_eq_of_bounded"}
A bounded holomorphic function on $\mathbb{C}^n$ is constant.
:::

::: proof
Let $\lvert f \rvert \le M$. For $\nu \ne 0$ and radii all equal to $R$, @eq:hsev-estimate gives $\lvert c_\nu \rvert \le M / R^{\lvert \nu \rvert}$ for each $R$. So $c_\nu = 0$, and the series on $\mathbb{C}^n$ has only the term $c_0$.
:::

## Mean values

For one variable, the value at the center of a disc is the mean over the disc. For $n$ variables this holds for balls and for polydiscs.

::: proposition prop:hsev-mean (Mean values) {lean="none: not in Mathlib for several complex variables"}
Let $E \subset \mathbb{C}^n$ be the polydisc $P(a, r)$ or the ball $B(a, r)$, and let $f \in \mathcal{O}(E)$.

1. If $f$ is integrable on $E$, then
$$ f(a) = \frac{1}{\lambda(E)} \int_E f \, d\lambda . $$ {#eq:hsev-mean}
2. If $f \in L^2(E)$, then
$$ \lvert f(a) \rvert^2 \, \lambda(E) \le \int_E \lvert f \rvert^2 \, d\lambda . $$ {#eq:hsev-l2-mean}
3. Let $\Omega \subseteq \mathbb{C}^n$ be open, $f \in \mathcal{O}(\Omega) \cap L^2(\Omega)$ and $\delta > 0$. For each $z \in \Omega$ whose polydisc with all radii $\delta$ lies in $\Omega$,
$$ \lvert f(z) \rvert^2 \le \frac{1}{(\pi \delta^2)^n} \int_\Omega \lvert f \rvert^2 \, d\lambda . $$ {#eq:hsev-l2-bound}
:::

::: proof
The idea is to average first over circles with center $a$, one in each complex line through $a$. We may take $a = 0$, since a translation does not change $\lambda$.

*Part 1.* For $\theta \in [0, 2\pi]$ the map $\zeta \mapsto e^{i\theta} \zeta$ sends $E$ onto $E$. It keeps lengths in $\mathbb{R}^{2n}$, so it preserves $\lambda$ by @prop:cvar-rotation. So $\int_E f(e^{i\theta} \zeta) \, d\lambda(\zeta)$ is the same number $I = \int_E f \, d\lambda$ for each $\theta$, and the same holds for $\lvert f \rvert$. By @thm:fub-tonelli the function $f(e^{i\theta} \zeta)$ is integrable on $[0, 2\pi] \times E$. By @thm:fub-fubini,
$$ I = \frac{1}{2\pi} \int_0^{2\pi} \int_E f(e^{i\theta} \zeta) \, d\lambda(\zeta) \, d\theta = \int_E \biggl( \frac{1}{2\pi} \int_0^{2\pi} f(e^{i\theta} \zeta) \, d\theta \biggr) d\lambda(\zeta) . $$
Fix $\zeta \in E$. The function $\tau \mapsto f(\tau \zeta)$ is holomorphic on an open set that contains the closed disc $\lvert \tau \rvert \le 1$. By @prop:cif-mean-value the inner mean is $f(0)$. So $I = \lambda(E) f(0)$.

*Part 2.* The set $E$ has finite measure, so $f \in L^2(E)$ is integrable. By part 1 and Hölder's inequality with the exponents 2 and 2, @thm:lsp-holder,
$$ \lambda(E) \lvert f(a) \rvert \le \int_E \lvert f \rvert \cdot 1 \, d\lambda \le \lambda(E)^{1/2} \Bigl( \int_E \lvert f \rvert^2 \, d\lambda \Bigr)^{1/2} . $$
Square and divide by $\lambda(E)$. *Part 3* is part 2 for the polydisc with center $z$, which has the volume $(\pi\delta^2)^n$.
:::

In the proposition $f$ need not extend to the closure of $E$. This is important in Chapter 3, where @eq:hsev-l2-bound makes the square integrable holomorphic functions a Hilbert space.

::: example ex:hsev-mean (The estimate for zw)
Let $f(z, w) = 1 + zw$ on $\Delta^2$. Then $f(0) = 1$ and $\lambda(\Delta^2) = \pi^2$. The functions $1$ and $zw$ are orthogonal, since $zw$ has the mean 0. By @eq:hsev-volume
$$ \int_{\Delta^2} \lvert zw \rvert^2 \, d\lambda = \Bigl( 2\pi \int_0^1 \rho^3 \, d\rho \Bigr)^2 = \frac{\pi^2}{4} . $$
So the right side of @eq:hsev-l2-mean is $\pi^2 + \frac{\pi^2}{4}$, and the left side is $\pi^2$. The other coefficients of the series add to the integral, and they do not change the value at the center.
:::

::: check chk:hsev-series
1. What is the coefficient of $z^2 w$ in the series of $\frac{1}{3 - z - w}$? Compare it with Cauchy's estimate on the polydisc $P(0, (1, 1))$, where $\lvert f \rvert \le 1$.
2. Let $\Omega = B_2$ and $a = 0$. For which radii $(r_1, r_2)$ does @thm:hsev-taylor promise that the series converges in $P(0, r)$?
3. In the proof of part 1 of @prop:hsev-mean, which property of $E$ is used? Name another open set with this property.
:::
