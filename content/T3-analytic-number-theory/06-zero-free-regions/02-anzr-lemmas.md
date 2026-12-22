---
title: Two lemmas on holomorphic functions
---

Our knowledge of $\zeta(s)$ near $\sigma = 1$ is a bound for $|\zeta(s)|$. The zeros show in $\frac{\zeta'}{\zeta}$. The path from the first to the second goes through $\log|\zeta(s)|$, the real part of a logarithm. So the first question is what a real part knows about the whole function.

## The real part bounds the function

The function $f(z) = \frac{2z}{1 + z}$ maps the disc $|z| < 1$ onto the half-plane $\operatorname{Re} w < 1$. Its real part is less than $1$, but $f(-0.9) = -18$. So an upper bound for $\operatorname{Re} f$ gives no bound on the whole disc. On the smaller disc $|z| \le \frac12$ it does: there $|f(z)| \le 2$, with equality at $z = -\frac12$. For a function with $f(0) = 0$ this example is the worst one. The **Borel-Carathéodory lemma** says so for every disc.

::: lemma lem:anzr-borel-caratheodory (Borel and Carathéodory)
Let $0 < r < R$. Let $f$ be holomorphic on an open set that contains the disc $|z - a| \le R$, and let $\operatorname{Re} f(z) \le A$ on the circle $|z - a| = R$.

1. If $f(a) = 0$, then for $|z - a| \le r$
$$ |f(z)| \le \frac{2r A}{R - r} , \qquad |f'(z)| \le \frac{2R A}{(R - r)^2} . $$ {#eq:anzr-borel-caratheodory}
2. For any value $f(a)$, we have $|f(z)| \le \frac{2r A}{R - r} + \frac{R + r}{R - r} |f(a)|$ for $|z - a| \le r$.
:::

::: proof
We may take $a = 0$. For part 1 let $f(z) = \sum_{n \ge 1} c_n z^n$. This series converges uniformly for $|z| \le R$ by @thm:cif-analytic. On the circle, $\operatorname{Re} f(R e^{i\theta})$ is half the sum of $c_n R^n e^{in\theta}$ and the conjugates of these terms. Integrate term by term, for $n \ge 1$:
$$ \int_0^{2\pi} \operatorname{Re} f(R e^{i\theta}) \, d\theta = 0 , \qquad \int_0^{2\pi} \operatorname{Re} f(R e^{i\theta}) \, e^{-in\theta} \, d\theta = \pi c_n R^n . $$
The integral of $e^{-in\theta}$ is $0$, so we may replace $\operatorname{Re} f$ by $\operatorname{Re} f - A$ in the second one. The function $A - \operatorname{Re} f$ is not negative, and so
$$ \pi |c_n| R^n \le \int_0^{2\pi} \big( A - \operatorname{Re} f(R e^{i\theta}) \big) \, d\theta = 2\pi A . $$
Hence $|c_n| \le \frac{2A}{R^n}$ for $n \ge 1$. With $x = \frac rR$ this gives
$$ |f(z)| \le 2A \sum_{n \ge 1} x^n = \frac{2A x}{1 - x} , \qquad |f'(z)| \le \frac{2A}{R} \sum_{n \ge 1} n x^{n - 1} = \frac{2A}{R (1 - x)^2} , $$
which are the two bounds. For part 2 use part 1 for $f - f(0)$, whose real part is at most $A + |f(0)|$ (@exr:anzr-borel-shift).
:::

The estimate of $c_n$ is the step that counts. Cauchy's estimate @eq:cif-estimates needs $|f|$ on the circle. Here an upper bound for the real part is enough, because its mean value is $0$. The Schwarz lemma gives a second proof (@exr:anzr-borel-equality).

::: figure fig:anzr-borel {fig=t3-anzr-borel width=0.95}
The function $f(z) = \frac{2z}{1 + z}$. Left: the circles of radius $\frac14$, $\frac12$ and $0.7$ in the unit disc. Right: their images in the half-plane $\operatorname{Re} w < 1$. The dots are $z = -\frac12$ and $f(-\frac12) = -2$, where the bound $\frac{2r}{1 - r}$ is reached.
:::

Both proofs of this chapter's main theorems use part 1, and only its bound for $f'$. Part 2 is used in @exr:anzr-entire.

## The near zeros

What does $\frac{f'}{f}$ look like close to a zero $\rho$ of $f$? For $\zeta$ and its first zero $\rho_1 = \frac12 + i\gamma_1$ with $\gamma_1 = 14.1347\ldots$ the program gives the following numbers at $s = \sigma + i\gamma_1$.

| $\sigma$ | $0.51$ | $0.6$ | $0.75$ | $1$ |
|---|---|---|---|---|
| $\frac{\zeta'}{\zeta}(s)$ | $99.595 - 0.082i$ | $9.601 - 0.079i$ | $3.609 - 0.074i$ | $1.624 - 0.066i$ |
| $\frac{1}{s - \rho_1}$ | $100$ | $10$ | $4$ | $2$ |

The term $\frac{1}{s - \rho_1}$ explains the large part, and the rest stays bounded. The next lemma proves this for every holomorphic function that we can bound, with an explicit error.

::: lemma lem:anzr-local (The local formula)
Let $R > 0$, and let $f$ be holomorphic on an open set that contains the disc $|s - s_0| \le R$. Let $f(s_0) \neq 0$ and
$$ \Big| \frac{f(s)}{f(s_0)} \Big| \le e^M \qquad (|s - s_0| \le R) . $$ {#eq:anzr-local-bound}
Let $\rho$ run over the zeros of $f$ with $|\rho - s_0| \le \frac R2$, each repeated as often as its multiplicity says. Then for $|s - s_0| \le \frac R4$, if $s$ is not a zero,
$$ \Big| \frac{f'}{f}(s) - \sum_\rho \frac{1}{s - \rho} \Big| \le \frac{16 M}{R} . $$ {#eq:anzr-local}
:::

::: proof
*Divide by the zeros.* There are finitely many $\rho$, since $f$ is not $0$ near $s_0$ (@thm:cif-identity). Put
$$ g(s) = \frac{f(s)}{f(s_0)} \prod_\rho \frac{s_0 - \rho}{s - \rho} . $$
After the removable singularities are filled, $g$ is holomorphic where $f$ is, $g(s_0) = 1$, and $g$ has no zero with $|s - s_0| \le \frac R2$.

*The bound survives.* On the circle $|s - s_0| = R$ we have $|s - \rho| \ge R - \frac R2 \ge |s_0 - \rho|$. So each factor is at most $1$ in absolute value, and $|g| \le e^M$ on this circle. By @cor:cif-maximum-boundary, $|g| \le e^M$ on the whole disc. Zeros of $f$ on the circle of radius $R$ do no harm, since we divide only by the zeros with $|\rho - s_0| \le \frac R2$.

*Take the logarithm.* The zeros of $g$ in the large disc are finite in number and farther than $\frac R2$ from $s_0$. So $g$ has no zero in some open disc about $s_0$ whose radius is a little larger than $\frac R2$. There $g = e^h$ with $h$ holomorphic and $h(s_0) = 0$ (@cor:cint-log-simply-connected). Moreover $\operatorname{Re} h = \log|g| \le M$.

*Use the first lemma.* Part 1 of @lem:anzr-borel-caratheodory for $h$ with the radii $\frac R4 < \frac R2$ gives
$$ |h'(s)| \le \frac{2 \cdot \frac R2 \cdot M}{(\frac R4)^2} = \frac{16M}{R} \qquad \big( |s - s_0| \le \tfrac R4 \big) . $$
Finally $h' = \frac{g'}{g} = \frac{f'}{f} - \sum_\rho \frac{1}{s - \rho}$.
:::

::: example ex:anzr-local (A function with one zero)
Let $f(z) = (1 - 4z) e^z$, $s_0 = 0$ and $R = 1$. On the unit disc $|f| \le 5e$, so $M = 1 + \log 5 = 2.609\ldots$ The zero $\frac14$ is near enough to count, and $\frac{f'}{f}(z) = \frac{1}{z - 1/4} + 1$. The true difference in @eq:anzr-local is $1$, and the lemma allows $16M = 41.8$. The constant is generous. This does not matter, since we need the shape of the formula.
:::

The three radii are shown in @fig:anzr-local. For $\zeta(s)$ and $L(s, \chi)$ we always take
$$ s_0 = \tfrac{17}{16} + it , \qquad R = \tfrac12 . $$ {#eq:anzr-center}
Then the large disc lies in $\frac{9}{16} \le \sigma \le \frac{25}{16}$, the zeros in the sum are those with $|\rho - s_0| \le \frac14$, and the formula holds at $\sigma + it$ for $\frac{15}{16} \le \sigma \le \frac{19}{16}$. The error is at most $32M$.

::: figure fig:anzr-local {fig=t3-anzr-local width=0.6}
The three circles of @lem:anzr-local about $s_0 = \frac{17}{16} + it$ with $R = \frac12$. The function is bounded in the large disc (solid). The zeros in the middle disc (dashed) are in the sum. The formula holds in the small disc (dotted). The five zeros (crosses) are invented: no zero of $\zeta(s)$ with $\sigma > \frac12$ is known.
:::

## One zero at a time

Let $s = \sigma + it$ lie to the right of all zeros $\rho = \beta + i\gamma$ in the sum. Then each term has a positive real part:
$$ \operatorname{Re} \frac{1}{s - \rho} = \frac{\sigma - \beta}{(\sigma - \beta)^2 + (t - \gamma)^2} > 0 . $$ {#eq:anzr-positive}
So in an upper bound for $-\operatorname{Re} \frac{f'}{f}(s)$ we may drop every zero that we do not want:
$$ - \operatorname{Re} \frac{f'}{f}(s) \le \frac{16M}{R} - \sum_{\rho \in S} \operatorname{Re} \frac{1}{s - \rho} $$ {#eq:anzr-one-sided}
for every set $S$ of the zeros $\rho$. We use this with one zero, or with two, or with none. The other zeros can only help. In particular we need not know how many there are.

::: check chk:anzr-lemmas
1. Let $f(0) = 0$ and $\operatorname{Re} f \le 1$ on $|z| = 1$. How large can $|f|$ be for $|z| \le \frac13$?
2. Where does the proof of @lem:anzr-local use that the zeros in the product satisfy $|\rho - s_0| \le \frac R2$?
3. Why is there no lower bound for $-\operatorname{Re} \frac{f'}{f}(s)$ like @eq:anzr-one-sided?
:::
