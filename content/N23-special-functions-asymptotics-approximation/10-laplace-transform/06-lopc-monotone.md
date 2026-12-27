---
title: Completely monotone functions
---

## Signs of all derivatives

The transform of a function $f \ge 0$ is positive and decreasing. More is true. By @eq:lopc-derivative $(-1)^n F^{(n)}(s) = \int_0^\infty t^n e^{-st} f(t) \, dt \ge 0$ for each $n$. Which functions have this property?

::: definition def:lopc-completely-monotone (Completely monotone function) {lean="none: Mathlib has AbsolutelyMonotoneOn for the case with all derivatives nonnegative; the tie comes with the Lean file of the volume"}
A **completely monotone function** is a function $F : (0, \infty) \to \mathbb{R}$ with derivatives of all orders and
$$ (-1)^n F^{(n)}(s) \ge 0 \qquad \text{for all } s > 0 \text{ and } n = 0, 1, 2, \dots $$ {#eq:lopc-completely-monotone}
:::

So $F$ is nonnegative, decreasing and convex, the function $-F'$ has these properties too, and so on. Examples are $\frac1s$, $e^{-s}$ and every constant $\ge 0$. @fig:lopc-monotone shows $\frac{1}{s + 1}$. The function $\frac1s$ is the transform of the constant function 1. The function $e^{-s}$ and the positive constants are not transforms of functions $f \ge 0$, as the uniqueness below shows, but they are integrals of $e^{-st}$ for a measure. For the point mass at $t = 1$ the integral is $e^{-s}$, and for the point mass at $t = 0$ it is 1.

::: figure fig:lopc-monotone {fig=n23-lopc-monotone width=0.8}
The completely monotone function $F(s) = \frac{1}{s + 1}$ and its first three derivatives $F'(s) = -\frac{1}{(s+1)^2}$, $F''(s) = \frac{2}{(s+1)^3}$ and $F'''(s) = -\frac{6}{(s+1)^4}$ for $0 \le s \le 3$. The signs alternate, and each of the curves tends to 0 without a change of direction.
:::

## Bernstein's theorem

::: theorem thm:lopc-bernstein (Bernstein) {lean="none: Mathlib has no representation theorem for completely monotone functions"}
A function $F : (0, \infty) \to \mathbb{R}$ is completely monotone if and only if there is a positive Borel measure $\mu$ on $[0, \infty)$ with
$$ F(s) = \int_{[0, \infty)} e^{-st} \, d\mu(t) < \infty \qquad \text{for all } s > 0 . $$ {#eq:lopc-bernstein}
The measure $\mu$ is unique. Its total mass is $F(0+) \le \infty$, and $\mu(\{0\}) = F(\infty) = \lim_{s \to \infty} F(s)$.
:::

The main part is the construction of $\mu$ from $F$. Here is the plan.

1. If $F$ is the transform of a function, then that function is the limit of the functions $L_n$ of the formula of Post and Widder. For a completely monotone $F$ these functions exist and they are $\ge 0$. So we take them as densities.
2. For $F(0+) < \infty$ we show that each $L_n$ has the same total mass, $F(0+) - F(\infty)$. Taylor's formula at the point $\infty$ gives $F$ back from $L_n$, with a kernel that tends to $e^{-su}$ uniformly.
3. The distribution functions of these densities are bounded and nondecreasing. By the selection lemma of @sec:opol-favard a subsequence converges at every point. The limit is the distribution function of $\mu$, and the integral passes to the limit.
4. For $F(0+) = \infty$ we apply this to $F(s + \varepsilon)$. Uniqueness shows that the measures for different $\varepsilon$ belong to one measure $\mu$.

::: proof
*From the measure to the function.* Let @eq:lopc-bernstein hold, and let $a > 0$. For $s > a$ and $n \ge 0$ the derivative of order $n$ of $e^{-st}$ in $s$ is at most $t^n e^{-at}$ in modulus, and this is at most $C_n e^{-at/2}$. The last function is integrable for $\mu$, since $F(\frac a2) < \infty$. So we can differentiate under the integral as often as we like (@thm:mct-parameter-derivative). This gives $(-1)^n F^{(n)}(s) = \int t^n e^{-st} \, d\mu(t) \ge 0$ for $s > a$, and $a > 0$ is arbitrary.

*Mass.* As $s$ decreases to 0, $e^{-st}$ increases to 1. By monotone convergence (@thm:mct-monotone) $F(0+) = \mu([0, \infty))$. As $s \to \infty$, $e^{-st}$ tends to 0 for $t > 0$ and is 1 for $t = 0$. By dominated convergence $F(\infty) = \mu(\{0\})$.

*Uniqueness.* We show more: if $\mu$ and $\nu$ are positive Borel measures on $[0, \infty)$ whose integrals $\int e^{-st} \, d\mu$ and $\int e^{-st} \, d\nu$ are finite and equal for all $s > a$, with some $a \ge 0$, then $\mu = \nu$. Let $M(v) = \mu([0, v])$. This is finite, because $M(v) \le e^{sv} \int e^{-st} \, d\mu(t)$ for $s > a$. Since $e^{-st} = \int_t^\infty s e^{-sv} \, dv$ for $s > 0$, Tonelli's theorem (@thm:fub-tonelli) gives
$$ \int_{[0, \infty)} e^{-st} \, d\mu(t) = s \int_0^\infty e^{-sv} M(v) \, dv . $$ {#eq:lopc-measure-by-parts}
So $M$ and the corresponding function for $\nu$ have the same transform for $s > a$. Both are continuous from the right. By @cor:lopc-unique they are equal at every point, and then $\mu = \nu$ by @thm:omeas-stieltjes.

*The derivatives at both ends.* Let $F$ be completely monotone with $F(0+) < \infty$, and let $G_n = (-1)^n F^{(n)}$. Then $G_n \ge 0$, $G_n' = -G_{n+1} \le 0$, and $G_n$ is decreasing. We claim that for $n \ge 1$
$$ s^n G_n(s) \to 0 \quad \text{as } s \to 0+ \text{ and as } s \to \infty . $$ {#eq:lopc-ends}
Since $G_n$ is decreasing, $\frac s2 G_n(s) \le \int_{s/2}^s G_n = G_{n-1}(\frac s2) - G_{n-1}(s)$. For $n = 1$ the right side is $F(\frac s2) - F(s)$, and it tends to 0 at both ends, because $F$ has finite limits there. For $n \ge 2$ we get $s^n G_n(s) \le 2^n (\frac s2)^{n-1} G_{n-1}(\frac s2)$, and induction gives the claim.

*The densities.* For $n \ge 1$ and $u > 0$ let
$$ L_n(u) = \frac{1}{n!} \Big( \frac nu \Big)^{n+1} G_n\Big( \frac nu \Big) \ge 0 . $$
We claim that for $x > 0$
$$ F(x) - F(\infty) = \frac{1}{(n-1)!} \int_x^\infty (y - x)^{n-1} G_n(y) \, dy = \int_0^\infty \Big( 1 - \frac{xu}{n} \Big)_+^{n-1} L_n(u) \, du , $$ {#eq:lopc-taylor}
where $w_+ = \max(w, 0)$, and for $n = 1$ the kernel is 1 for $u < \frac1x$ and 0 for $u \ge \frac1x$. For $n = 1$ the first integral is $\int_x^\infty (-F')$, so the first equation holds. We go from $n - 1$ to $n$ by parts:
$$ \int_x^\infty (y - x)^{n-1} G_n(y) \, dy = \Big[ -(y - x)^{n-1} G_{n-1}(y) \Big]_x^\infty + (n - 1) \int_x^\infty (y - x)^{n-2} G_{n-1}(y) \, dy . $$
The bracket is 0 by @eq:lopc-ends. The second equation in @eq:lopc-taylor is the substitution $y = \frac nu$. As $x \to 0+$ the kernel increases to 1. So by monotone convergence
$$ \int_0^\infty L_n(u) \, du = F(0+) - F(\infty) . $$ {#eq:lopc-density-mass}

*A uniform limit.* Let $\varphi_n(w) = (1 - \frac wn)_+^{n-1}$ for $w \ge 0$ and $n \ge 2$. These functions are decreasing, with values in $[0, 1]$, and $\varphi_n(w) \to e^{-w}$ for each $w$. The convergence is uniform on $[0, \infty)$. To see this, let $\varepsilon > 0$ and choose points $0 = w_0 < w_1 < \dots < w_m$ such that $e^{-w}$ changes by at most $\varepsilon$ on each $[w_{j-1}, w_j]$ and $e^{-w_m} \le \varepsilon$. For large $n$ the difference $|\varphi_n - e^{-w}|$ is at most $\varepsilon$ at all $w_j$. Both functions decrease, so it is at most $2\varepsilon$ between two of these points and after $w_m$.

With the mass @eq:lopc-density-mass, this turns @eq:lopc-taylor into
$$ F(x) = F(\infty) + \lim_{n \to \infty} \int_0^\infty e^{-xu} L_n(u) \, du \qquad (x > 0) . $$ {#eq:lopc-almost}

*The limit of the measures.* Let $M_n(v) = F(\infty) + \int_0^v L_n(u) \, du$ for $v \ge 0$ and $M_n(v) = 0$ for $v < 0$. These functions are nondecreasing with values in $[0, F(0+)]$. As in @eq:lopc-measure-by-parts,
$$ F(\infty) + \int_0^\infty e^{-xu} L_n(u) \, du = x \int_0^\infty e^{-xv} M_n(v) \, dv . $$
By @lem:opol-selection there is a subsequence with $M_{n_j}(v) \to M(v)$ for every $v$, and $M$ is nondecreasing with values in $[0, F(0+)]$. By dominated convergence and @eq:lopc-almost
$$ F(x) = x \int_0^\infty e^{-xv} M(v) \, dv \qquad (x > 0) . $$
Let $\mu$ be the Lebesgue-Stieltjes measure of the function $M(v+)$, which is nondecreasing and continuous from the right (@thm:omeas-stieltjes). It has no mass on $(-\infty, 0)$, where $M = 0$, so $\mu([0, v]) = M(v+)$ for $v \ge 0$. This is $M(v)$ except at countably many points. So @eq:lopc-measure-by-parts gives $\int e^{-xt} \, d\mu(t) = F(x)$ for all $x > 0$.

*Functions with $F(0+) = \infty$.* For $\varepsilon > 0$ the function $s \mapsto F(s + \varepsilon)$ is completely monotone, and its limit at 0 is $F(\varepsilon) < \infty$. So it has a measure $\mu_\varepsilon$. Let $\nu_\varepsilon$ be the measure with the density $e^{\varepsilon t}$ with respect to $\mu_\varepsilon$. For $s > \varepsilon$
$$ \int e^{-st} \, d\nu_\varepsilon(t) = \int e^{-(s - \varepsilon) t} \, d\mu_\varepsilon(t) = F(s) . $$
If $\varepsilon$ and $\varepsilon'$ are two positive numbers, then $\nu_\varepsilon$ and $\nu_{\varepsilon'}$ have the same integrals for all $s > \max(\varepsilon, \varepsilon')$. By the uniqueness above they are equal. So all $\nu_\varepsilon$ are one measure $\mu$, and @eq:lopc-bernstein holds for each $s > 0$.
:::

The proof shows why the formula with real numbers is useful. The Bromwich integral would give a function $f$, but it does not show that $f \ge 0$, and here $f$ may not exist.

::: example ex:lopc-monotone (Which functions are completely monotone?)
The function $\frac{1}{s + 1}$ is completely monotone, since $(-1)^n F^{(n)}(s) = \frac{n!}{(s + 1)^{n+1}} > 0$. Its measure has the density $e^{-t}$. The total mass is $F(0+) = 1$.

The function $\frac1s$ has the Lebesgue measure on $[0, \infty)$, with infinite mass. More generally $s^{-a}$ with $a > 0$ has the density $\frac{t^{a-1}}{\Gamma(a)}$.

The function $F(s) = \ln\big( 1 + \frac1s \big)$ has the density $\frac{1 - e^{-t}}{t}$. For a proof, let $H$ be the transform of this density. Then $H'(s) = -\int_0^\infty (1 - e^{-t}) e^{-st} \, dt = \frac{1}{s + 1} - \frac1s = F'(s)$, and both $H$ and $F$ tend to 0 as $s \to \infty$.

The function $e^{-s^2}$ is positive and decreasing on $(0, \infty)$, but it is not completely monotone. The first wrong sign is in the second derivative, $(4s^2 - 2) e^{-s^2}$, which is negative for $s < \frac{1}{\sqrt2}$. At $s = \frac12$ it is $-e^{-1/4} = -0.7788$.
:::

Bernstein's theorem also gives properties that the signs do not show at once. A completely monotone function is the restriction of a function that is holomorphic for $\operatorname{Re} s > 0$, by the same differentiation under the integral with complex $s$. If it is 0 at one point $s > 0$, then $\mu = 0$, and so $F = 0$ everywhere. And the Cauchy-Schwarz inequality for $\int t e^{-st} \, d\mu$ gives $F'(s)^2 \le F(s) F''(s)$, so $\ln F$ is convex if $F \ne 0$. The function $e^{-s^2}$ fails this last test at every point.

::: pitfall pit:lopc-finitely-many-signs (Finitely many signs are not enough)
The signs must be right for all orders. The function $F(s) = \big( (1 - s)_+ \big)^{5}$ has continuous derivatives up to the order 4, and all of them have the right sign. But it is not completely monotone, because its derivative of order 5 jumps at $s = 1$. No repair near $s = 1$ helps: $F$ is 0 for $s \ge 1$, and a completely monotone function that is 0 at one point is 0 everywhere.
:::

::: check chk:lopc-monotone
1. Find the measure of $F(s) = \frac{1 + e^{-s}}{s} + 2$.
2. Is $\frac{1}{1 + s^2}$ completely monotone?
3. Let $F(s) = \int e^{-st} \, d\mu(t)$ as in Bernstein's theorem. What is the measure of the function $F(s + 1)$, and what is the measure of $e^{-s} F(s)$?
:::
